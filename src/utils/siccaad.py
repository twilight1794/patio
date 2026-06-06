from lxml.html import document_fromstring
from requests import Session, Response

def iniciar_sesion(usuario: str, contrasena: str) -> Session:
    sesion = Session()
    r = sesion.get("https://www.siccaad.unam.mx/accounts/login/")
    doc = document_fromstring(r.text)
    try:
        csrfmt = doc.xpath("//input[@name=\"csrfmiddlewaretoken\"]/@value")[0]
    except IndexError:
        pass
    r = sesion.post("https://www.siccaad.unam.mx/accounts/login/", data={
        "csrfmiddlewaretoken": csrfmt,
        "username": usuario,
        "password": contrasena
    })
    if r.url == "https://www.siccaad.unam.mx/accounts/login/":
        raise Exception("Correo o contraseña incorrecta")
    elif r.url == "https://www.siccaad.unam.mx/students/":
        raise Exception("Cuenta de estudiante")
    return sesion

def obtener_grupos(sesion: Session) -> list[dict]:
    r = sesion.get("https://www.siccaad.unam.mx/professors/home/")
    doc = document_fromstring(r.text)
    grupos = []
    titulos = doc.xpath("//h5[@class=\"card-title\"]")
    return titulos

if __name__ == "__main__":
    import sys
    a = iniciar_Sesion(sys.argv[1], input())