import xml.etree.ElementTree as ET

tree = ET.parse("9.1_personas.xml")
root = tree.getroot()

for persona in root.findall("persona"):
    nombre = persona.find("nombre").text
    edad = persona.find("edad").text
    print(nombre, edad)