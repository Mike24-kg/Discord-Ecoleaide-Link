from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
import array as arr
import shutil
import pyautogui
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import discord
from discord.ext import commands

TOKEN = '###'
bot = commands.Bot(command_prefix='.')
@bot.event
async def on_ready():
    print('BOT ONLINE')
    driver = webdriver
    pyauto = pyautogui
    x = 0
    y = 0
    timer = 0
    list_names = '0'
    file_names = '0'
    driver_path = "F:\Downloads\chromedriver_win3210\chromedriver.exe"
    brave_path =  "C://Program Files//BraveSoftware//Brave-Browser//Application//brave.exe"
    option = driver.ChromeOptions()
    option.binary_location = brave_path
    driver = webdriver.Chrome(executable_path=driver_path, chrome_options=option)
    driver.maximize_window()
    driver.get('https://stps.ecoleaide.com/home.htm')
    driver.find_element_by_xpath('//*[@id="username_temp"]').send_keys('###')
    driver.find_element_by_xpath('//*[@id="form-password"]').send_keys('###')
    time.sleep(1)
    driver.find_element_by_xpath('//*[@id="div-login"]/div[2]/form/button').click()
    driver.find_element_by_xpath('//*[@id="navbar"]/ul/li[6]/a/i').click()
    driver.find_element_by_xpath('//*[@id="navbar"]/ul/li[6]/ul/li/a').click()
    while True:
        while x <= 9:
        
            xpath_name = f'//*[@id="dataRow_{x}"]/td[1]'
            try:
                file_name = driver.find_element_by_xpath(xpath_name).text
            except:
                break
            print(file_name)

            if file_name in list_names:
                print('INCLUDED')
                time.sleep(2)
                x = x + 1

            else:
                list_names = list_names + " , " + file_name
                print('NOT INCLUDED')
                time.sleep(2)
                xpath_name1 = f'//*[@id="dataRow_{x}"]/td[7]/a'
                time.sleep(5)
                driver.find_element_by_xpath(xpath_name1).click()
                time.sleep(2)

                try:
                    driver.find_element_by_xpath('//*[@id="attachmentList"]/div/div/div[2]/b/div/table/tbody/tr/td[3]/a').click() 
                
                except:
                    pass

                try:
                    driver.find_element_by_xpath('//*[@id="attachmentList"]/div/div/div[2]/table/tbody/tr/td[3]/a').click()
                except:
                    pass

                time.sleep(5)
                pyauto.moveTo(792, 508)
                pyauto.click()
                time.sleep(4)
            
                file_name0 = driver.find_element_by_xpath('//*[@id="attachmentList"]/div/div/div[2]/b/div/table/tbody/tr/td[1]').text  
                driver.find_element_by_xpath('//*[@id="attachmentList"]/div/div/div[3]/button').click()
                path_name = f"C://Users//rejua//Downloads//{file_name0}"

                if file_name0 in file_names:
                    pass
                else:
                    try:
                        shutil.move(path_name, "F:\School_files" )
                        print('SENDING MESSAGE')
                        c = bot.get_channel(904379883084447794)
                        await c.send(file_name0, file=discord.File(f"F://School_files//{file_name0}") )
                    except:
                        pass

                file_names = file_names + " , " + file_name0
                
                x = x + 1
            
        x = 0
        time.sleep(5)
        print('COMPLETE')
bot.run(TOKEN)
