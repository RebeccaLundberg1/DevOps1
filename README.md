# DevOps1 - Inlämningsuppgift
**Rebecca Lundberg, DevOps25M**  
*2026-06-01*

## Del 2 - Praktisk tillämpning
### Vad gör applikationen?
Applikationen är en enkel räknare och består av funktioner för att:
- addera 
- subtrahera
- multiplicera 
- dividera

Applikationen är skriven med språket Python och innehåller även unittester med pytest. Testad med Python version 3.9.


### Hur kör man applikationen lokalt?
1. Kolla så du har Python installerad och uppdaterad på din enhet (minst version 3.9):  
*Windows:* `python --version`  
*Mac/Linux:* `python3 --version`  
Om inte eller om äldre version ladda ner från https://www.python.org/downloads/

2. Klona ner repositoryt från GitHub till din lokala enhet:  
`git clone https://github.com/RebeccaLundberg1/DevOps1.git`

3. Installera dependencies:  
*Windows:* `pip install -r requirements.txt`  
*Mac/Linux:* `pip3 install -r requirements.txt`  

4. Kör räknefunktionerna manuellt i Python-terminalen:  
   - **Starta Python-terminalen:**  
   *Windows:* `python`  
   *Mac/Linux:* `python3`  

   - **Testa funktionerna med heltal eller decimaltal (exempel nedan)**
      ```
      >>> import calculator  
      >>> calculator.add(2, 2) 
      4 
      >>> calculator.subtract(2.5 , 1)
      1.5
      ```
   - **Gå ur terminalen med:**
   `exit()`

5. Kör unittesterna med pytest:  
*Windows:* `python -m pytest -v`  
*Mac/Linux:* `python3 -m pytest -v` 


### Så fungerar CI-pipeline
CI-pipeline körs på den senaste versionen av Ubuntu och kommer triggas vid push eller pull request mot main-branchen. 

1. Hämtar ner all kod till en virtuell Ubuntu-maskin
2. Installerar Python version 3.9
3. Installerar dependencies baserat på requirements.txt
4. Kollar så att kodstilen följer Pythonstandard men med radlängd max 120 tecken med Flake8.
5. Kollar så att koden är konsekvent formaterad med Black
6. Kollar så att argument och returvärden är korrekt typade med Mypy. 
7. Kör unittesterna i test_calculator.py 

