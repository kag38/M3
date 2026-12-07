import os
from plantuml import PlantUML

os.makedirs("img", exist_ok=True)
server = PlantUML(url="https://www.plantuml.com/plantuml/png/")
response = server.processes_file("scheme.uml", outfile="img/output.png")
print(response)
