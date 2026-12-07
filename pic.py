from plantuml import PlantUML

server = PlantUML(url="https://www.plantuml.com/plantuml/png/")
response = server.processes_file("scheme.uml", outfile="img/output.png")
print(response)
