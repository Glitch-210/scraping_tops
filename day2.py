from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time,csv


edge_options = Options() #web browser

service = Service('..\drivers\msedgedriver.exe') 
driver = webdriver.Edge(service=service,options=edge_options)

driver.get('https://quotes.toscrape.com')
time.sleep(5)

quotes = driver.find_elements(By.CLASS_NAME,'text')
print('Quotes:\n')

# # for html css id classname designer
# for q in quotes:
#     print(q.text)
    
# let's save it in csv
with open('quotes.csv','w',newline='',encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["Quote"])
    
    for i in quotes:
        writer.writerow([i.text])

driver.quit()