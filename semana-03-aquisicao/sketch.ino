#include <DHT.h>

const int PINO_BOTAO = 2;
const int PINO_LED = 8;
const int PINO_POT = A0;
const int PINO_DHT = 4;
const unsigned long INTERVALO_AMOSTRA_MS = 1000;

DHT dht(PINO_DHT, DHT22);
unsigned long ultimaAmostra = 0;

const char* classificarEstado(int bruto, float temperaturaDht, float temperaturaEscalada) {
  if (bruto < 0 || bruto > 1023 || isnan(temperaturaDht)) {
    return "FALHA";
  }
  if (temperaturaEscalada >= 85.0) {
    return "PERIGO";
  }
  if (temperaturaEscalada >= 70.0) {
    return "ATENCAO";
  }
  return "NORMAL";
}

void setup() {
  pinMode(PINO_BOTAO, INPUT_PULLUP);
  pinMode(PINO_LED, OUTPUT);
  Serial.begin(9600);
  dht.begin();
  Serial.println("tempo_ms,botao,pot_bruto,dht22_C");
}

void loop() {
  const bool pressionado = digitalRead(PINO_BOTAO) == LOW;
  digitalWrite(PINO_LED, pressionado ? HIGH : LOW);

  const unsigned long agora = millis();
  if (agora - ultimaAmostra < INTERVALO_AMOSTRA_MS) {
    return;
  }
  ultimaAmostra = agora;

  const int bruto = analogRead(PINO_POT);
  const float temperaturaDht = dht.readTemperature();

  Serial.print(agora);
  Serial.print(",");
  Serial.print(pressionado ? 1 : 0);
  Serial.print(",");
  Serial.print(bruto);
  Serial.print(",");
  if (isnan(temperaturaDht)) {
    Serial.println("INVALIDA");
  } else {
    Serial.print(temperaturaDht, 1);
    Serial.println();
  }
}
