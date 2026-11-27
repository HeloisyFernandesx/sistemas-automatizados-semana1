#include <DHT.h>

const int PINO_BOTAO = 2;
const int PINO_LED = 8;
const int PINO_POT = A0;
const int PINO_DHT = 4;
const unsigned long INTERVALO_LEITURA_MS = 2000;

DHT dht(PINO_DHT, DHT22);
unsigned long ultimaLeitura = 0;

const char* classificarEstado(float temperatura, int bruto) {
  if (isnan(temperatura)) {
    return "FALHA DE SENSOR";
  }
  if (temperatura >= 40.0 || bruto >= 750) {
    return "ALARME";
  }
  if (temperatura >= 30.0 || bruto >= 400) {
    return "ATENCAO";
  }
  return "NORMAL";
}

void setup() {
  pinMode(PINO_BOTAO, INPUT_PULLUP);
  pinMode(PINO_LED, OUTPUT);
  Serial.begin(9600);
  dht.begin();
  ultimaLeitura = millis();
}

void loop() {
  // Com o pull-up, pressionar o botão liga D2 ao GND.
  const bool pressionado = digitalRead(PINO_BOTAO) == LOW;
  digitalWrite(PINO_LED, pressionado ? HIGH : LOW);

  // O LED é atualizado mesmo entre as leituras do DHT22.
  const unsigned long agora = millis();
  if (agora - ultimaLeitura < INTERVALO_LEITURA_MS) {
    return;
  }
  ultimaLeitura = agora;

  const int bruto = analogRead(PINO_POT);
  const float temperatura = dht.readTemperature();

  Serial.print("BTN=");
  Serial.print(pressionado ? "PRESSIONADO" : "LIBERADO");
  Serial.print(" | POT=");
  Serial.print(bruto);
  Serial.print(" | TEMP=");
  if (isnan(temperatura)) {
    Serial.print("INVALIDA");
  } else {
    Serial.print(temperatura, 1);
    Serial.print(" C");
  }
  Serial.print(" | ESTADO=");
  Serial.println(classificarEstado(temperatura, bruto));
}
