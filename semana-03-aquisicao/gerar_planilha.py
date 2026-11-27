import csv
from pathlib import Path

import xlsxwriter


ROOT = Path(__file__).parent
OUTPUT = ROOT / "planilha-aquisicao.xlsx"
HEADERS = [
    "Tempo (ms)",
    "Botão (0/1)",
    "Potenciômetro bruto",
    "DHT22 (°C)",
    "Percentual (%)",
    "Temperatura escalada (°C)",
    "Corrente (mA)",
    "Tensão (V)",
    "Estado",
]


def load_samples():
    with (ROOT / "amostras.csv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def main():
    workbook = xlsxwriter.Workbook(OUTPUT)
    sheet = workbook.add_worksheet("Amostras")
    tests = workbook.add_worksheet("Limites e testes")

    title = workbook.add_format({"bold": True, "font_size": 14, "font_color": "#12304A"})
    note = workbook.add_format({"text_wrap": True, "valign": "top", "font_color": "#42566A"})
    header = workbook.add_format({"bold": True, "bg_color": "#12304A", "font_color": "#FFFFFF", "text_wrap": True, "valign": "vcenter"})
    number = workbook.add_format({"num_format": "0.00"})
    raw_format = workbook.add_format({"num_format": "0"})
    status_formats = {
        "NORMAL": workbook.add_format({"bg_color": "#D9EAD3", "font_color": "#274E13"}),
        "ATENÇÃO": workbook.add_format({"bg_color": "#FFF2CC", "font_color": "#7F6000"}),
        "PERIGO": workbook.add_format({"bg_color": "#FCE5CD", "font_color": "#783F04"}),
        "FALHA": workbook.add_format({"bg_color": "#F4CCCC", "font_color": "#990000"}),
    }

    sheet.merge_range("A1:I1", "Aquisição documentada — Semana 3", title)
    sheet.merge_range("A2:I2", "Cole as quatro colunas do Monitor Serial em A:D. As colunas E:I calculam a escala, o modelo analógico e o estado.", note)
    sheet.write_row("A4", HEADERS, header)
    samples = load_samples()
    for row_number, sample in enumerate(samples, start=4):
        excel_row = row_number + 1
        button = int(sample["botao"])
        raw = int(sample["pot_bruto"])
        dht_value = sample["dht22_C"]
        sheet.write_number(row_number, 0, int(sample["tempo_ms"]), raw_format)
        sheet.write_number(row_number, 1, button, raw_format)
        sheet.write_number(row_number, 2, raw, raw_format)
        if dht_value == "INVALIDA":
            sheet.write_string(row_number, 3, dht_value)
            dht_valid = False
        else:
            sheet.write_number(row_number, 3, float(dht_value), number)
            dht_valid = True

        pct = raw * 100 / 1023
        state = "FALHA" if not dht_valid else "PERIGO" if pct >= 85 else "ATENÇÃO" if pct >= 70 else "NORMAL"
        values = [pct, pct, 4 + 16 * pct / 100, 10 * pct / 100, state]
        formulas = [
            f'=IF(OR(C{excel_row}<0,C{excel_row}>1023),"",100*C{excel_row}/1023)',
            f'=E{excel_row}',
            f'=IF(OR(E{excel_row}="",NOT(ISNUMBER(D{excel_row}))),"",4+16*E{excel_row}/100)',
            f'=IF(E{excel_row}="","",10*E{excel_row}/100)',
            f'=IF(OR(E{excel_row}="",NOT(ISNUMBER(D{excel_row}))),"FALHA",IF(F{excel_row}>=85,"PERIGO",IF(F{excel_row}>=70,"ATENÇÃO","NORMAL")))',
        ]
        for column, (formula, result) in enumerate(zip(formulas, values), start=4):
            sheet.write_formula(row_number, column, formula, number if column < 8 else None, result)

    sheet.freeze_panes(4, 0)
    sheet.autofilter(3, 0, 3 + len(samples), len(HEADERS) - 1)
    widths = [13, 13, 21, 14, 16, 25, 16, 13, 14]
    for column, width in enumerate(widths):
        sheet.set_column(column, column, width)
    for status, fmt in status_formats.items():
        sheet.conditional_format(4, 8, 3 + len(samples), 8, {"type": "text", "criteria": "containing", "value": status, "format": fmt})

    chart = workbook.add_chart({"type": "line"})
    chart.add_series({
        "name": "Temperatura escalada",
        "categories": ["Amostras", 4, 0, 3 + len(samples), 0],
        "values": ["Amostras", 4, 5, 3 + len(samples), 5],
        "line": {"color": "#2F80ED", "width": 2.25},
        "marker": {"type": "circle", "size": 5},
    })
    chart.set_title({"name": "Tendência da temperatura escalada"})
    chart.set_x_axis({"name": "Tempo (ms)"})
    chart.set_y_axis({"name": "Temperatura (°C)", "min": 0, "max": 100, "major_unit": 10})
    chart.set_legend({"none": True})
    chart.set_size({"width": 820, "height": 420})
    sheet.insert_chart("A14", chart)

    tests.merge_range("A1:D1", "Casos de teste e limites do ADC", title)
    tests.merge_range("A2:D2", "A conversão é discreta. O valor bruto inteiro mais próximo do limite pode ficar ligeiramente abaixo ou acima da porcentagem nominal.", note)
    tests.write_row("A4", ["Potenciômetro bruto", "Percentual calculado", "Estado esperado", "Verificação"], header)
    boundary_cases = [
        (0, "NORMAL"), (512, "NORMAL"), (715, "NORMAL"), (716, "NORMAL"),
        (717, "ATENÇÃO"), (718, "ATENÇÃO"), (869, "ATENÇÃO"),
        (870, "PERIGO"), (871, "PERIGO"), (1023, "PERIGO"),
    ]
    for row_number, (raw, expected) in enumerate(boundary_cases, start=4):
        excel_row = row_number + 1
        percent = raw * 100 / 1023
        state = "PERIGO" if percent >= 85 else "ATENÇÃO" if percent >= 70 else "NORMAL"
        tests.write_number(row_number, 0, raw, raw_format)
        tests.write_formula(row_number, 1, f"=100*A{excel_row}/1023", number, percent)
        tests.write_string(row_number, 2, expected, status_formats[expected])
        tests.write_string(row_number, 3, "Passou" if expected == state else "Revisar")
    tests.set_column("A:A", 21)
    tests.set_column("B:B", 22)
    tests.set_column("C:C", 20)
    tests.set_column("D:D", 18)
    tests.freeze_panes(4, 0)
    workbook.close()


if __name__ == "__main__":
    main()
