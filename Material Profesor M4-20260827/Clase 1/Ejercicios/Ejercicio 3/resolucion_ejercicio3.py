# tenemos la siguiente lista de usuarios:
usuarios = ["Juan\n", "Pedro\n", "Ana\n", "Julieta\n", "Fernanda\n"]
# nos solicitaron que creemos y guardemos en un archivo llamado usuarios.txt estos usuarios. 


# Resolución:
with open("usuarios.txt", "w") as archivo:
    # Escribe cada usuario en una línea del archivo
    archivo.writelines(usuarios)

print("Usuarios guardados en usuarios.txt")