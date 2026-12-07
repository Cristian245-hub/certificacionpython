def crear_perfil(nombre, **datos):
    return {"nombre": nombre, **datos}

perfil = crear_perfil(
    "Cristian",
    segundo_nombre="Alexis",
    numero_control="2987",
    semestre=2,
    carrera="Programación"
)


print(perfil["nombre"], perfil["segundo_nombre"],
      perfil["numero_control"], perfil["semestre"],
      perfil["carrera"])


perfil = crear_perfil(
    "alejandra",
    segundo_nombre="ale",
    numero_control="2987",
    semestre=2,
    carrera="Programación"
)


print(perfil["nombre"], perfil["segundo_nombre"],
      perfil["numero_control"], perfil["semestre"],
      perfil["carrera"])