// ESP32 clásico, Arduino-ESP32 3.x. ADC1 disponible con las radios activas.
// La caja no lleva pantalla: todo el monitoreo y el control van por el celular
// (BLE principal y Wi-Fi AP local). En la carcasa solo hay un LED bicolor de estado.
#include <Arduino.h>
#include <OneWire.h>
#include <DallasTemperature.h>
#include <WiFi.h>
#include <WebServer.h>
#include <LittleFS.h>
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLE2902.h>
#include <atomic>
#if __has_include("config.h")
#include "config.h"
#else
#include "config.example.h"
#endif

constexpr int EN_TEC=25, PWM_TEC=26, ALARMA=27;
// LED bicolor de cátodo común en el nicho, 330 Ω por ánodo.
// Verde fijo: encendido. Verde intermitente: celular conectado.
// Rojo fijo: carga o aire fuera de 2–8 °C. Rojo intermitente: bloqueo o baja tensión.
constexpr int LED_VERDE=16, LED_ROJO=17;
constexpr int sondas[]={32,33,34,35};
constexpr float beta[]={3435,3435,3435,3435}, ajuste[]={0,0,0,0};
constexpr float referencia=3300, escala=6.1;
enum { APAGADO, ENFRIAR, MEDICINAS_2_8C };
const char *modos[]={"APAGADO","ENFRIAR","MEDICINAS_2_8C"};
enum { SONDA=1, CALOR=2, FRIO=4, ALTA=8, BAJA=16, FUERA=32, SALIDA=64 };
std::atomic<int> pedido{APAGADO};
std::atomic<bool> anunciar{false}, enlazado{false};
std::atomic<int> clientes{0};
struct Muestra {
  uint32_t ms;
  int t[4],mv,modo,pwm,avisos;
};
QueueHandle_t ultima;
WebServer web(80);
BLECharacteristic *datos[3];
bool portal=false;

float milivoltios(int pin){
  uint32_t suma=0;
  for(int i=0;i<16;i++) suma+=analogReadMilliVolts(pin);
  return suma/16.f;
}

void control(void*){
  OneWire bus(sondas[0]);
  DallasTemperature carga(&bus);
  carga.begin();
  carga.setResolution(10);
  int bloqueo=ledcAttach(PWM_TEC,490,8)?0:SALIDA;
  bool baja=false, marcha=false;
  for(;;){
    Muestra x{};
    x.ms=millis();
    x.modo=pedido.load();
    x.mv=lroundf(milivoltios(36)*escala);
    float t[4];
    carga.requestTemperatures();
    for(int i=0;i<4;i++){
      float u=i?milivoltios(sondas[i]):0;
      t[i]=!i?carga.getTempCByIndex(0)+ajuste[0]:(u<160 || u>3050)?NAN:
        1.f/(1.f/298.15f+logf(u/(referencia-u))/beta[i])-273.15f+ajuste[i];
      if(!isfinite(t[i]) || t[i]<-9.9f || t[i]>99.8f || (!i && t[i]>60)){
        bloqueo|=SONDA;
        x.t[i]=999;
      }else x.t[i]=lroundf(t[i]*10);
    }
    if(t[2]>=70 || t[3]>=70) bloqueo|=CALOR;
    if(t[0]<2 || t[1]<2) bloqueo|=FRIO;
    if(x.mv>14800) bloqueo|=ALTA;
    if(x.mv<=11800) baja=true;
    if(x.mv>=12300) baja=false;
    if(bloqueo || baja || !x.modo || t[1]<=3 || t[0]<= (x.modo==ENFRIAR?3:5))
      marcha=false;
    else if(t[1]>=4 && t[0]>=(x.modo==ENFRIAR?4:7)) marcha=true;
    x.pwm=marcha?255:0;
    if(!x.pwm) digitalWrite(EN_TEC,LOW);
    if(!(bloqueo&SALIDA) && !ledcWrite(PWM_TEC,x.pwm)){
      bloqueo|=SALIDA;
      x.pwm=0;
    }
    digitalWrite(EN_TEC,x.pwm?HIGH:LOW);
    bool fuera=t[0]<2 || t[1]<2 || t[0]>8 || t[1]>8;
    x.avisos=bloqueo|(baja?BAJA:0)|(fuera?FUERA:0);
    digitalWrite(ALARMA,(bloqueo || baja || (fuera && x.modo)) && x.ms%2000<500);
    bool fallo=bloqueo || baja, destello=x.ms%1000<500;
    digitalWrite(LED_ROJO,fallo?destello:fuera);
    digitalWrite(LED_VERDE,!fallo && !fuera && (destello || !enlazado.load()));
    xQueueOverwrite(ultima,&x);
    delay(200);
  }
}

bool ordenar(String s){
  for(int i=0;i<3;i++){
    if(s==String("\"")+modos[i]+"\""){
      pedido.store(i);
      return true;
    }
  }
  return false;
}
class Orden:public BLECharacteristicCallbacks {
  void onWrite(BLECharacteristic *c) override { ordenar(c->getValue()); }
};
class Conexion:public BLEServerCallbacks {
  void onConnect(BLEServer*) override { clientes++; }
  void onDisconnect(BLEServer*) override {
    if(clientes.load()>0) clientes--;
    anunciar=true;
  }
};
#define UUID(n) "cab1000" n "-72ab-4c21-a540-2184abc012ef"
void iniciarBLE(){
  BLEDevice::init("Enfriador-Medicinas");
  auto servidor=BLEDevice::createServer();
  servidor->setCallbacks(new Conexion());
  auto servicio=servidor->createService(BLEUUID(UUID("0")),20);
  const char *ids[]={UUID("1"),UUID("2"),UUID("3")};
  for(int i=0;i<3;i++){
    datos[i]=servicio->createCharacteristic(ids[i],BLECharacteristic::PROPERTY_READ|BLECharacteristic::PROPERTY_NOTIFY);
    datos[i]->addDescriptor(new BLE2902());
  }
  servicio->createCharacteristic(UUID("4"),BLECharacteristic::PROPERTY_WRITE)->setCallbacks(new Orden());
  servicio->start();
  auto anuncio=BLEDevice::getAdvertising();
  anuncio->addServiceUUID(UUID("0"));
  anuncio->setScanResponse(true);
  anuncio->start();
}

String temperaturas(const Muestra &x){
  char s[24];
  snprintf(s,sizeof s,"[%d,%d,%d,%d]",x.t[0],x.t[1],x.t[2],x.t[3]);
  return String(s);
}
void publicar(const Muestra &x){
  String valores[]={temperaturas(x),String(x.mv),
    String("[")+x.modo+","+x.pwm+","+x.avisos+","+(x.ms%1000000)+"]"};
  for(int i=0;i<3;i++){
    datos[i]->setValue(valores[i]);
    datos[i]->notify();
  }
}

constexpr int N=600;
Muestra registro[N];
int cabeza=0,total=0;
void csv(){
  web.setContentLength(CONTENT_LENGTH_UNKNOWN);
  web.send(200,"text/csv; charset=utf-8","");
  web.sendContent("ms,carga_dC,aire_dC,base1_dC,base2_dC,mV,modo,pwm,avisos\n");
  for(int i=0;i<total;i++){
    auto &x=registro[(cabeza-total+i+N)%N];
    char fila[100];
    snprintf(fila,sizeof fila,"%lu,%d,%d,%d,%d,%d,%s,%d,%d\n",
      (unsigned long)x.ms,x.t[0],x.t[1],x.t[2],x.t[3],x.mv,modos[x.modo],x.pwm,x.avisos);
    web.sendContent(fila);
  }
  web.sendContent("");
}
void cors(){
  web.sendHeader("Access-Control-Allow-Origin","*");
  web.sendHeader("Access-Control-Allow-Methods","GET, POST, OPTIONS");
  web.sendHeader("Access-Control-Allow-Headers","Content-Type");
  web.sendHeader("Access-Control-Allow-Private-Network","true");
  web.sendHeader("Cache-Control","no-store");
}
void iniciarAP(){
  String credencial=WIFI_CREDENCIAL;
  if(credencial=="CAMBIAR_CREDENCIAL_WIFI" || credencial.length()<12 || credencial.length()>63) return;
  WiFi.mode(WIFI_AP);
  IPAddress ip(192,168,4,1);
  if(!WiFi.softAPConfig(ip,ip,IPAddress(255,255,255,0)) ||
     !WiFi.softAP("Enfriador-Medicinas-AP",credencial.c_str())) return;
  for(auto ruta:{"/api/status","/api/mode","/api/log.csv"})
    web.on(ruta,HTTP_OPTIONS,[]{ cors(); web.send(204); });
  web.on("/api/status",HTTP_GET,[]{
    cors();
    Muestra x;
    xQueuePeek(ultima,&x,portMAX_DELAY);
    web.send(200,"application/json",String("{\"t\":")+temperaturas(x)+",\"mv\":"+x.mv+
      ",\"modo\":\""+modos[x.modo]+"\",\"pwm\":"+x.pwm+",\"avisos\":"+x.avisos+",\"ms\":"+x.ms+"}");
  });
  web.on("/api/mode",HTTP_POST,[]{
    cors();
    bool ok=web.header("Content-Type").startsWith("application/json") && ordenar(web.arg("plain"));
    web.send(ok?202:400,"application/json",ok?"true":"false");
  });
  const char *campos[]={"Content-Type"};
  web.collectHeaders(campos,1);
  web.on("/api/log.csv",HTTP_GET,[]{ cors(); csv(); });
  if(LittleFS.begin(false)){
    web.serveStatic("/",LittleFS,"/index.html");
    web.serveStatic("/index.html",LittleFS,"/index.html");
    web.serveStatic("/manifest.json",LittleFS,"/manifest.json");
    web.serveStatic("/icon.svg",LittleFS,"/icon.svg");
    web.serveStatic("/sw.js",LittleFS,"/sw.js");
  }
  web.begin();
  portal=true;
}
void setup(){
  pinMode(EN_TEC,OUTPUT);
  digitalWrite(EN_TEC,LOW);
  pinMode(ALARMA,OUTPUT);
  pinMode(LED_VERDE,OUTPUT);
  pinMode(LED_ROJO,OUTPUT);
  digitalWrite(LED_VERDE,HIGH);
  ultima=xQueueCreate(1,sizeof(Muestra));
  if(!ultima || xTaskCreatePinnedToCore(control,"control",4096,nullptr,4,nullptr,1)!=pdPASS)
    for(;;){ digitalWrite(ALARMA,HIGH); digitalWrite(LED_VERDE,LOW); digitalWrite(LED_ROJO,HIGH); delay(500); }
  iniciarBLE();
  iniciarAP();
}
void loop(){
  if(anunciar.exchange(false)) BLEDevice::startAdvertising();
  if(portal) web.handleClient();
  enlazado=clientes.load()>0 || (portal && WiFi.softAPgetStationNum()>0);
  static uint32_t antes=millis()-1000;
  Muestra x;
  if(millis()-antes>=1000 && xQueuePeek(ultima,&x,0)){
    antes=millis();
    registro[cabeza]=x;
    cabeza=(cabeza+1)%N;
    if(total<N) total++;
    publicar(x);
  }
  delay(10);
}
