import csv
from pathlib import Path

import xlsxwriter


ROOT = Path(__file__).parent
OUTPUT = ROOT / "planilha-aquisicao.xlsx"
HEADERS = [
    "Amostra",
    "Botão (0/1)",
    "Potenciômetro bruto",
    "Percentual (%)",
    "Temperatura escalada (°C)",
    "DHT22 (°C)",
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

    title = workbook.add_format({"bold": True, "font_size": 14, "font_color": "#1F1F1F"})
    note = workbook.add_format({"text_wrap": True, "valign": "top", "font_color": "#404040"})
    header = workbook.add_format({"bold": True, "bg_color": "#E8EAED", "font_color": "#202124", "text_wrap": True, "valign": "vcenter", "bottom": 1, "bottom_color": "#DADCE0"})
    number = workbook.add_format({"num_format": "0.00"})
    raw_format = workbook.add_format({"num_format": "0"})
    status_formats = {
        "NORMAL": workbook.add_format({"bg_color": "#D9EAD3", "font_color": "#274E13"}),
        "ATENÇÃO": workbook.add_format({"bg_color": "#FFF2CC", "font_color": "#7F6000"}),
        "PERIGO": workbook.add_format({"bg_color": "#FCE5CD", "font_color": "#783F04"}),
        "FALHA": workbook.add_format({"bg_color": "#F4CCCC", "font_color": "#990000"}),
    }

    sheet.merge_range("A1:I1", "Aquisição documentada — Semana 3", title)
    sheet.merge_range("A2:I2", "Cole amostra, botão e bruto nas colunas A:C e a leitura DHT22 na coluna F. Preserve as fórmulas em D:E e G:I.", note)
    sheet.write_row("A4", HEADERS, header)
    samples = load_samples()
    for row_number, sample in enumerate(samples, start=4):
        excel_row = row_number + 1
        button = int(sample["botao"])
        raw = int(sample["bruto"])
        dht_value = sample["dht22_C"]
        sheet.write_number(row_number, 0, int(sample["amostra"]), raw_format)
        sheet.write_number(row_number, 1, button, raw_format)
        sheet.write_number(row_number, 2, raw, raw_format)
        if dht_value == "INVALIDA":
            sheet.write_string(row_number, 5, dht_value)
            dht_valid = False
        else:
            sheet.write_number(row_number, 5, float(dht_value), number)
            dht_valid = True

        pct = raw * 100 / 1023
        state = "FALHA" if not dht_valid else "PERIGO" if pct >= 85 else "ATENÇÃO" if pct >= 70 else "NORMAL"
        formulas = [
            f'=IF(OR(C{excel_row}<0,C{excel_row}>1023),"",100*C{excel_row}/1023)',
            f'=D{excel_row}',
            f'=IF(OR(D{excel_row}="",NOT(ISNUMBER(F{excel_row}))),"",4+16*D{excel_row}/100)',
            f'=IF(D{excel_row}="","",10*D{excel_row}/100)',
            f'=IF(OR(D{excel_row}="",NOT(ISNUMBER(F{excel_row}))),"FALHA",IF(E{excel_row}>=85,"PERIGO",IF(E{excel_row}>=70,"ATENÇÃO","NORMAL")))',
        ]
        values = [pct, pct, 4 + 16 * pct / 100, 10 * pct / 100, state]
        columns = [3, 4, 6, 7, 8]
        for column, formula, result in zip(columns, formulas, values):
            sheet.write_formula(row_number, column, formula, number if column != 8 else None, result)

    sheet.freeze_panes(4, 0)
    sheet.autofilter(3, 0, 3 + len(samples), len(HEADERS) - 1)
    widths = [12, 13, 21, 16, 25, 14, 16, 13, 14]
    for column, width in enumerate(widths):
        sheet.set_column(column, column, width)
    for status, fmt in status_formats.items():
        sheet.conditional_format(4, 8, 3 + len(samples), 8, {"type": "text", "criteria": "containing", "value": status, "format": fmt})

    chart = workbook.add_chart({"type": "line"})
    chart.add_series({
        "name": "Temperatura escalada",
        "categories": ["Amostras", 4, 0, 3 + len(samples), 0],
        "values": ["Amostras", 4, 4, 3 + len(samples), 4],
        "line": {"color": "#2F80ED", "width": 2.25},
        "marker": {"type": "circle", "size": 5},
    })
    chart.set_title({"name": "Tendência da temperatura escalada"})
    chart.set_x_axis({"name": "Amostra"})
    chart.set_y_axis({"name": "Temperatura (°C)", "min": 0, "max": 100, "major_unit": 10})
    chart.set_legend({"none": True})
    chart.set_size({"width": 820, "height": 420})
    sheet.insert_chart("A14", chart)

    tests.merge_range("A1:D1", "Casos de teste de fronteira", title)
    tests.merge_range("A2:D2", "Limites de processo do exercício. A coluna C calcula o estado, incluindo falha para percentual fora de 0–100%.", note)
    tests.write_row("A4", ["Percentual de teste", "Estado esperado", "Estado calculado", "Verificação"], header)
    boundary_cases = [
        (-1.0, "FALHA"), (0.0, "NORMAL"), (69.99, "NORMAL"),
        (70.0, "ATENÇÃO"), (70.01, "ATENÇÃO"), (84.99, "ATENÇÃO"),
        (85.0, "PERIGO"), (100.0, "PERIGO"), (100.01, "FALHA"),
    ]
    for row_number, (percent, expected) in enumerate(boundary_cases, start=4):
        excel_row = row_number + 1
        state = "FALHA" if percent < 0 or percent > 100 else "PERIGO" if percent >= 85 else "ATENÇÃO" if percent >= 70 else "NORMAL"
        tests.write_number(row_number, 0, percent, number)
        tests.write_string(row_number, 1, expected, status_formats[expected])
        tests.write_formula(row_number, 2, f'=IF(OR(A{excel_row}<0,A{excel_row}>100),"FALHA",IF(A{excel_row}>=85,"PERIGO",IF(A{excel_row}>=70,"ATENÇÃO","NORMAL")))', status_formats[state], state)
        tests.write_string(row_number, 3, "Passou" if expected == state else "Revisar")
    tests.set_column("A:A", 21)
    tests.set_column("B:B", 22)
    tests.set_column("C:C", 20)
    tests.set_column("D:D", 18)
    tests.freeze_panes(4, 0)
    workbook.close()


if __name__ == "__main__":
    main()
