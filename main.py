meme={'lol':'una respuesta algo gracioso','cringe':'algo raro o embarazoso','rofl':'uns respuesta a una broma','sheesh':'liger desaprobacion','creepy':'aterrador,siniestro','aggro':'ponerse enojado/agresivo'}
word=input('escribi un aplabra que no entiendas')
if word in meme.keys():
    print(meme[word])
else:
    print(word,'no esta en el diccionario')
