from ByteArrayUtils import *
import math

debug = False
PART_SIZE = 16


class EncTable:
    def __init__(self, file, pos):
        self.stage = hex(getHalf(file, pos))
        self.encOverallRate = getHalf(file, pos + 2)
        self.encRates = []
        i = 0
        nextEntry = pos + 4
        while i < 32:
            enemyEncounterID = getHalf(file, nextEntry)
            enemyEncounterRate = getHalf(file, nextEntry + 2)
            currentEntry = [enemyEncounterID, enemyEncounterRate]
            self.encRates.append(currentEntry)
            nextEntry += 4
            i += 1

        self.size = 0x84

    def getRate(self, ind):
        return self.encRates[ind]

    def getAllRates(self):
        rates = []
        for e in self.encRates:
            rates.append(e[1])
        return rates

    def print(self):
        table = ""
        table += f"Stage: {self.stage}"
        table += f"\nOverall Encounter Rate: {self.encOverallRate}\n"
        i = 0
        while i < 4:
            j = 0
            while j < 8:
                currentInd = j * 4 + i
                index = str(self.encRates[currentInd][0]).zfill(2)
                rate = str(self.encRates[currentInd][1]).zfill(2)
                table += f"\t{index}: {rate}"
                j += 1
            table += "\n"
            i += 1
        return table

    def print_csv(self, extra_columns):
        extra_commas = len(extra_columns.split(','))
        csv = f'\n{extra_columns},{self.stage},{self.encOverallRate},,'
        for encounter in self.encRates:
            csv += '\n'
            csv += ',' * extra_commas
            csv += f',,{encounter[0]},{encounter[1]}'
        return csv

    def getOverallRate(self):
        return self.encOverallRate


def generateIndex(file, length):
    if debug:
        print("writeIndex parameters: len: {0}".format(length))
    i = 0
    ind = []
    head = 8
    while i < length:
        titlePos = head + i * 32
        titleLen = deriveStringLength(file, titlePos)
        title = getString(file, titlePos, titleLen)
        if title[:3] == "dam":
            i += 1
            continue
        pos = getWord(file, head + i * 32 + 20, 'hex')    # get position from file as hex string
        nextIndex = [title, pos]
        ind.append(nextIndex)
        i += 1
    return ind


def getIndexPart(index, part):
    indexPart = ""
    indexSegment = index[(part*PART_SIZE):(part*PART_SIZE+PART_SIZE)]
    i = 0
    for ind in indexSegment:
        if i < 10:
            indexPart += f"[{i}]\t\t{ind[0]}\n"
        else:
            indexPart += f"[{0}]\t{1}\n".format(i, ind[0])
        i += 1
    return indexPart


def getTables(file, index, part, option):
    selectedID = part * PART_SIZE + option
    print(selectedID)
    position = int(index[selectedID][1], 16)
    print(hex(position))
    tableLength = int("0x84", 16)
    tableArray = []
    i = 0
    currentTablePos = position
    while i < 8:
        nextTable = EncTable(file, currentTablePos)
        tableArray.append(nextTable)
        currentTablePos += tableLength
        i += 1
    return tableArray


def getTablesAll(file, index):
    selectedID = 0
    tableArray = {}
    while selectedID < len(index):
        name = index[selectedID][0].split('.')[0]
        position = int(index[selectedID][1], 16)
        print(hex(position))
        tableLength = 0x84
        i = 0
        currentTablePos = position
        tableArray[name] = {}
        while i < 8:
            nextTable = EncTable(file, currentTablePos)
            tableArray[name][i] = nextTable
            currentTablePos += tableLength
            i += 1
        selectedID += 1
    return tableArray
