meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Significa normalmente que algo te parecio gracioso o que te mueres de risa",
            "AURA": "Aura es cuando algo o alguien hase una cosa que dependiendo de lo que haya hecho su aura baja o sube aunque cabe requalcar que hay muchos tipos de aura"
}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
    
    # ¿Qué debemos hacer si se encuentra la palabra?

else:
    print("la palabra no se encuentra en el diccionario")
    
    # ¿Qué hacer si no se encuentra la palabra?
