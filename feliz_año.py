import time
from datetime import datetime

while True:
    ahora = datetime.now()
    print(ahora.strftime("%d/%m/%Y %H:%M:%S"))
    
    if ahora.year >= 2026:
        print("Feliz año nuevo", ahora.year)
        break
        
    time.sleep(1)   