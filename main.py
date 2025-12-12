import xlwt

from ectFileUtils import *
import math
import glob
import csv as csv_fxns
import os
from aklz import Aklz

wb = xlwt.Workbook()
for filepath in glob.glob('./ect_files/*.ect'):

    filename = os.path.basename(filepath)
    base_name = filename.split('.')[0]

    with open(filepath, 'rb') as fh:
        ba = bytearray(fh.read())
    if Aklz.is_compressed(ba):
        aklz = Aklz()
        ba = aklz.decompress(ba)

    if '099' in base_name:
        header = 8
        indexLength = getHalf(ba, 4)
        index = generateIndex(ba, indexLength)

        table_dict = getTablesAll(ba, index)
        ordered_table_key_list = sorted(list(set([n.split('_')[0] for n in table_dict.keys()])))
        ordered_table_dict = {n: {} for n in ordered_table_key_list}
        for t_name, table in table_dict.items():
            parts = t_name.split('_')
            key, ind = parts[0], parts[1]
            ordered_table_dict[key][ind] = table

        for t_name, tables in ordered_table_dict.items():
            tables = sorted(tables)

        csv_dict = {}
        for t_name, tables in ordered_table_dict.items():
            csv = 'Region Index, Encounter Index, Stage, Overall Encounter Rate, Encounter ID, Encounter Chance'
            for r_ind, table_list in tables.items():
                for e_ind, table in table_list.items():
                    csv += table.print_csv(extra_columns=f'{r_ind},{e_ind}')
            csv_dict[t_name] = csv

    else:
        cursor = 0
        tables = []
        while cursor < len(ba):
            next_table = EncTable(ba, cursor)
            tables.append(next_table)
            cursor += next_table.size
        csv_out = 'Encounter Index, Stage, Overall Encounter Rate, Encounter ID, Encounter Chance'
        for i, table in enumerate(tables):
            csv_out += table.print_csv(extra_columns=f'{i+1}')

        csv_dict = {base_name: csv_out}

    for name, entry in csv_dict.items():
        ws = wb.add_sheet(name)
        rows = entry.split('\n')
        for rowx, row in enumerate(rows):
            cols = row.split(',')
            for colx, value in enumerate(cols):
                ws.write(rowx, colx, value)

wb.save('./encounter_tables.xls')

print('done')
