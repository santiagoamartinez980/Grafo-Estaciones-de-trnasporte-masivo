palabra = input()
t= input()

out = ""  

def accion(t, i):
    if t == "h":
        if i == "p":
            return "q"
        elif i == "q":
            return "p"
        elif i == "d":
            return "b"
        elif i == "b":
            return "d"

    elif t == "v":
        if i == "p":
            return "b"
        elif i == "q":
            return "d"
        elif i == "d":
            return "q"
        elif i == "b":
            return "p"

    elif t == "r":
        if i == "p":
            return "d"
        elif i == "q":
            return "b"
        elif i == "d":
            return "p"
        elif i == "b":
            return "q"

if len(t)==1:
    for cont in range(len(palabra)):
        out += accion(t, palabra[cont])
    if t=="h" or t=="r":
        print(out[::-1])
    else:
        print(out)

else:
    for instruccion in t:
        temp = ""
        for letra in palabra:
            temp += accion(instruccion, letra)
        if instruccion == "h" or instruccion == "r":
            temp = temp[::-1]
        palabra = temp  
    print(palabra)
