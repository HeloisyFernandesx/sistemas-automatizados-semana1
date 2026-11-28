#include <DHT.h>

const int PINO_BOTAO = 2;
const int PINO_LED_ALARME = 8;
const int PINO_POT = A0;
const int PINO_DHT = 4;
const unsigned long INTERVALO_AMOSTRA_MS = 2000;

DHT dht(PINO_DHT, DHT22);
unsigned long amostra = 0;
unsigned long ultimaAmostra = 0;

const char* classificarEstado(int bruto, float percentual, float temperaturaDht) {
  if (bruto < 0 || bruto > 1023 || isnan(temperaturaDht) ||
      percentual < 0.0 || percentual > 100.0) {
    return "FALHA";
  }
  if (temperaturaDht >= 40.0 || percentual >= 85.0) return "PERIGO";
  if (temperaturaDht > 30.0 || percentual >= 70.0) return "ATENCAO";
  return "NORMAL";
}

void setup() {
  pinMode(PINO_BOTAO, INPUT_PULLUP);
  pinMode(PINO_LED_ALARME, OUTPUT);
  Serial.begin(9600);
  dht.begin();
  Serial.println("amostra,botao,bruto,pct,tempC,dht22_C,estado");
}

void loop() {
  const unsigned long agora = millis();
  if (agora - ultimaAmostra < INTERVALO_AMOSTRA_MS) {
    return;
  }
  ultimaAmostra = agora;

  const bool botaoPressionado = digitalRead(PINO_BOTAO) == LOW;
  const int bruto = analogRead(PINO_POT);
  const float percentual = 100.0 * bruto / 1023.0;
  const float temperaturaEscalada = percentual;
  const float temperaturaDht = dht.readTemperature();
  const char* estado = classificarEstado(bruto, percentual, temperaturaDht);
  const bool falha = bruto < 0 || bruto > 1023 || isnan(temperaturaDht) ||
                     percentual < 0.0 || percentual > 100.0;

  // Mantém o comando direto do botão e também sinaliza PERIGO/FALHA.
  const bool alarme = temperaturaDht >= 40.0 || percentual >= 85.0;
  digitalWrite(PINO_LED_ALARME,
               (botaoPressionado || alarme || falha) ? HIGH : LOW);

  Serial.print(amostra++);
  Serial.print(",");
  Serial.print(botaoPressionado ? 1 : 0);
  Serial.print(",");
  Serial.print(bruto);
  Serial.print(",");
  Serial.print(percentual, 2);
  Serial.print(",");
  Serial.print(temperaturaEscalada, 2);
  Serial.print(",");
  if (isnan(temperaturaDht)) {
    Serial.print("INVALIDA");
  } else {
    Serial.print(temperaturaDht, 1);
  }
  Serial.print(",");
  Serial.println(estado);
}
