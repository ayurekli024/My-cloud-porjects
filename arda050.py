import pickle


def main():
    # 1. Makaleden kelime frekans sözlüğünü oluştur
    freq_dict = createFrequencyDictionary("makale.txt")

    # 2. Sözlüğü ikili (binary) dosyaya kaydet
    saveDictionaryToBinary(freq_dict, "kelime_frekanslari.dat")

    # 3. İkili dosyadan sözlüğü geri yükle
    loaded_dict = loadDictionaryFromBinary("kelime_frekanslari.dat")

    # 4. Sırala ve en sık kullanılan ilk 10 kelimeyi yazdır
    displayTopTenWords(loaded_dict)


def createFrequencyDictionary(fileName):
    infile = open(fileName, "r", encoding="utf-8")
    text = infile.read()
    infile.close()

    # Türkçe karakter duyarlı küçük harf dönüşümü
    text = text.replace("İ", "i").replace("I", "ı").lower()
    # Noktalama işaretlerini temizleme (yalnızca harf ve boşlukları tut)
    cleaned_text = ""
    for ch in text:
        if ch.isalpha() or ch.isspace():
            cleaned_text += ch

    words = cleaned_text.split()
    # Kelime frekans sözlüğünü oluşturma
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    return freq


def saveDictionaryToBinary(dictionaryName, fileName):
    outfile = open(fileName, "wb")
    pickle.dump(dictionaryName, outfile)
    outfile.close()


def loadDictionaryFromBinary(fileName):
    infile = open(fileName, "rb")
    dictionaryName = pickle.load(infile)
    infile.close()
    return dictionaryName


def displayTopTenWords(freqDict):
    # Sözlük öğelerini (kelime, frekans) tuple'ları olarak frekansa göre büyükten küçüğe sırala
    sorted_words = sorted(freqDict.items(), key=lambda x: x[1], reverse=True)

    print("En sık kullanılan ilk 10 kelime:")
    for word, count in sorted_words[:10]:
        print(f"{word}: {count}")


main()
