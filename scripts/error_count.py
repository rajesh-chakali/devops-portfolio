Rajesh = 0

with open("logs/app.log") as log_file:
   for line in log_file:
      if "ERROR"  in line:
            Rajesh = Rajesh + 1
print(f"found  {Rajesh} ERROR  lines")
