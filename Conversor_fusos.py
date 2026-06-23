from datetime import datetime
import pytz
fusos = {
    "São Paulo":"America/Sao_Paulo",
    "Brasília":"America/Sao_Paulo",
    "Nova York":"America/New_York",
    "Londres":"Europe/London",
    "Tóquio":"Asia/Tokyo"
}
cities = input("Dihgite uma dessas cidades: [São Paulo; Brasília; Nova York; Londres; Tóquio]" )
if cities in fusos:
    fuso_horario = pytz.timezone(fusos[cities])
    hora_fuso = datetime.now(fuso_horario).strftime("%d/%m/%Y %H:%M:%S")
    print(f"Hora atual em {cities} é {hora_fuso}")
else:
    print("Cidade não inserida no sistema")