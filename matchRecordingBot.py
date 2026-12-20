from riotwatcher import LolWatcher, ApiError
from pprint import pprint as pp
import json
import requests
import re
import pyperclip as clip
import pyautogui as pya
import time
import webbrowser
from subprocess import Popen
import subprocess
import pydirectinput
import urllib3
import ssl
import os
import glob
import random
import math
from PIL import Image, ImageDraw,ImageFont,ImageOps
import numpy as np
import shutil
from random import randrange
from simple_youtube_api.Channel import Channel
from simple_youtube_api.LocalVideo import LocalVideo
import sys

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
riotApiKey = os.environ["RIOT_API_KEY"]
watcher = LolWatcher(riotApiKey)
platformRoutingValue = "NA1"
summonerName = "YOUR_SUMMONER_NAME"
region="americas"



def findMatch():
  rand=random.randint(1, 3)
  if rand == 1:
    url = 'https://www.leagueofgraphs.com/replays/with-high-kda/euw/master'
  elif rand == 2:
    url = 'https://www.leagueofgraphs.com/replays/with-high-kda/na/master'
  else:
    url = 'https://www.leagueofgraphs.com/replays/with-high-kda/kr/master'
  webbrowser.open(url)#open website
  time.sleep(4)
  j=0
  while j == 0:
    watchButton = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\watch.png', confidence=.8)
    if watchButton:
        j = 1
        time.sleep(2)
    else:
        time.sleep(2)
  watchButton = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\watch.png', confidence=.8)
  pya.moveTo(watchButton)
  time.sleep(2)
  pya.click()#move to watch button and click
  time.sleep(2)

  downloadButton = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\download.png', confidence=.8)
  pya.moveTo(downloadButton)
  time.sleep(2)
  pya.click()#move to download button and click
  time.sleep(2)
  pya.press('esc')#escape overlay of download
  time.sleep(2)
  

  victoryButton = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\victory.png', confidence=.8)
  pya.moveTo(victoryButton)
  time.sleep(2)
  pya.click()#move to victory buton
  time.sleep(2)



  pya.hotkey('alt', 'd')#select web address
  time.sleep(2)
  pya.hotkey('ctrl', 'c')#copy web address
  time.sleep(1)  # ctrl-c is usually very fast but your program may execute faster
  pya.hotkey('alt','f4')
  time.sleep(2)
  

def decodeMatchId():
  e='nothing'
  link = clip.paste()
  letters=''
  
  m=re.search('\/([0-9]+)',link)
  if m:
    number = m.group(1)

  m=re.search('\/([krnaeuw]+)\/',link)
  if m:
    letters=m.group(1)
    
  if letters == 'kr':
    matchCode=str(letters.upper()) + '_' + str(number)
    regionCode = letters
  else:
    matchCode=str(letters.upper()) + '1_'+ str(number)
    regionCode = str(letters.upper() + '1')
  batLetters=str(letters.upper()) + '_'+ str(number)
  return matchCode,regionCode,batLetters

def matchDetails(matchNumber,regionLetters):
  matchInfo = watcher.match.by_id(regionLetters,matchNumber)
  with open('json_data.json', 'w',encoding="utf-8") as outfile:
    json.dump(matchInfo, outfile)
  print('saved match info')
  return matchInfo
  
def calculateKDA(finalInfo):
  n=0
  highestPlayer=0
  playerNumber=-1
  while n < 10:
      if (finalInfo['info']['participants'][n]['deaths'])==0:
        player=float(((finalInfo['info']['participants'][n]['kills'])+(finalInfo['info']['participants'][n]['assists'])))
        if player > highestPlayer:
          highestPlayer=player
          playerNumber=n
      else:
        player=float(((finalInfo['info']['participants'][n]['kills'])+(finalInfo['info']['participants'][n]['assists']))/(finalInfo['info']['participants'][n]['deaths']))
        if player > highestPlayer:
          highestPlayer=player
          playerNumber=n
          
       
      n=n+1
  print("this is player number >>>>>>  " + str(playerNumber))
  return highestPlayer,playerNumber

def playerDetails(highestKDA,playerNumber,finalInfo):
  championName= finalInfo['info']['participants'][playerNumber]['championName']
  teamPosition= finalInfo['info']['participants'][playerNumber]['teamPosition']
  teamColor= finalInfo['info']['participants'][playerNumber]['teamId']
  return championName,teamPosition,teamColor


def runningReplay(matchNumber,batLetters):
  
  batFile="LoG_Game_" + batLetters + ".bat"
  print(batFile)
  # p = Popen(batFile, cwd=r"C:\Users\YOUR_USERNAME\Downloads\replays")
  # stdout, stderr = p.communicate()
  Popen(('C:\\Users\\YOUR_USERNAME\Downloads\\' + batFile),creationflags=subprocess.CREATE_NEW_CONSOLE)

  i=0
  emergencyExit = 0
  while i == 0:
    startImage = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\startimage.png', confidence=.8)
    if startImage:
      i = 1
      print("match has started, confirming through time")
    elif emergencyExit > 120:
        sys.exit('took too long')
    else:
      time.sleep(2)
      emergencyExit = emergencyExit + 2
  
  # waiting for match time to reach 5, so we know the match has actually began
  matchTimeLive = 0
  time.sleep(3)
  while matchTimeLive < 5.0:
    
    ssl._create_default_https_context = ssl._create_unverified_context
    response = requests.get("https://127.0.0.1:2999/replay/playback",  verify=False)
    
    matchTimeLive=response.json()['time']
    time.sleep(1)
    

  pya.moveTo(startImage)
  time.sleep(2)
  pydirectinput.click()
  time.sleep(.5)
  print("found and clicked start image")
  time.sleep(2)

def replayControls(teamColor,playerNumber):
  print("enter replay controls")
  print("this is player number"+ str(playerNumber))
  time.sleep(2)
  if teamColor == 100:
    pydirectinput.press('f1')
    print("f1 - blue side")
  else:
    pydirectinput.press('f2')
    print("f2 - red side")
  time.sleep(2)
  pydirectinput.press('u')#time controls
  print("u")
  time.sleep(2)
  pydirectinput.press('o')#scoreboard
  print("o")
  time.sleep(4)

  if playerNumber == 0:
    pydirectinput.press('1')
    print("pressed 1")
    enemy = 5
  elif playerNumber == 1:
    pydirectinput.press('2')
    print("pressed 2")
    enemy = 6
  elif playerNumber == 2:
    pydirectinput.press('3')
    print("pressed 3")
    enemy = 7
  elif playerNumber == 3:
    pydirectinput.press('4')
    print("pressed 4")
    enemy = 8
  elif playerNumber == 4:
    pydirectinput.press('5')
    print("pressed 5")
    enemy = 9
  elif playerNumber == 5:
    pydirectinput.press('q')
    print("pressed q")
    enemy = 0
  elif playerNumber == 6:
    pydirectinput.press('w')
    print("pressed w")
    enemy = 1
  elif playerNumber == 7:
    pydirectinput.press('e')
    print("pressed e")
    enemy = 2
  elif playerNumber == 8:
    pydirectinput.press('r')
    print("pressed r")
    enemy = 3
  elif playerNumber == 9:
    pydirectinput.press('l')
    print("pressed l")
    enemy = 4
  
  time.sleep(3)
  pydirectinput.press('t')
  print("camera lock")
  time.sleep(2)
  pydirectinput.press('j')
  print("start recording")
  p=0
  while p < 1:
    
    continue1 = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\continue.png', confidence=.8)
    if continue1:
      pydirectinput.press('k')
      print("stop recording")
      p = 2
      time.sleep(2)
      pydirectinput.press('esc')
      time.sleep(2)
      exitButton = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\exitgame.png', confidence=.8)
      time.sleep(2)
      pya.moveTo(exitButton)
      time.sleep(2)
      pydirectinput.click()
      time.sleep(4)
      pydirectinput.press('esc')
      time.sleep(1)

    else:
      time.sleep(2)
  return enemy


def thumbnailMaker(champion,enemy,playerPosition,lowerRank,regionLetters):
  print('entering thumbnails maker')
  #move temp images for current thumbnail (champions,position, rank, regoion)

  #getting champion banner
  championBannerPre = (('C:\\Users\\YOUR_USERNAME\\Documents\\pythonfiles\\leagueRecording\\tempStorage\\thumbnail\\croppedBanner\\')+ str(champion))
  championBannerList = glob.glob(championBannerPre + '*.jpg')
  length = len(championBannerList)
  championBannerFinal = championBannerList[randrange(length)]
  print(championBannerFinal)
  shutil.copyfile(championBannerFinal, r'C:\Users\YOUR_USERNAME\Documents\pythonfiles\leagueRecording\tempStorage\thumbnail\champion.jpg')
  
  #getting enemy banner
  enemyBannerPre = (('C:\\Users\\YOUR_USERNAME\\Documents\\pythonfiles\\leagueRecording\\tempStorage\\thumbnail\\croppedBanner\\')+ str(enemy))
  enemyBannerList = glob.glob(enemyBannerPre + '*.jpg')
  length = len(enemyBannerList)
  enemyBannerFinal = enemyBannerList[randrange(length)]
  print(enemyBannerFinal)
  shutil.copyfile(enemyBannerFinal, r'C:\Users\YOUR_USERNAME\Documents\pythonfiles\leagueRecording\tempStorage\thumbnail\enemy.jpg')

  #getting location
  locationPre = 'C:\\Users\\YOUR_USERNAME\\Documents\\pythonfiles\\leagueRecording\\tempStorage\\thumbnail\\locations\\' + regionLetters + '.png'
  shutil.copyfile(locationPre, r'C:\Users\YOUR_USERNAME\Documents\pythonfiles\leagueRecording\tempStorage\thumbnail\location.png')

  #getting rank
  rankPre = 'C:\\Users\\YOUR_USERNAME\\Documents\\pythonfiles\\leagueRecording\\tempStorage\\thumbnail\\ranks\\' + lowerRank + '.png'
  shutil.copyfile(rankPre, r'C:\Users\YOUR_USERNAME\Documents\pythonfiles\leagueRecording\tempStorage\thumbnail\rank.png')
  
  ############opening filmora to change text##############
  Popen((r'C:\Program Files (x86)\Wondershare\Wondershare Filmora\Wondershare Filmora 11.exe',r'C:\Users\YOUR_USERNAME\Desktop\thumbnailMakerBetter.wfp'),creationflags=subprocess.CREATE_NEW_CONSOLE)
  j=0
  while j == 0:
    startImage = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\exportbutton.png', confidence=.8)
    if startImage:
        j = 1
        print('starting editing process')
        time.sleep(2)
    else:
        time.sleep(2)
        print('waiting for filmora to open')
  
  time.sleep(2)
  pya.moveTo(272,651)
  time.sleep(2)
  pya.click(clicks=2)
  time.sleep(2)
  #click on champion text
  locations=[(1250,185),(1682,143),(1140,323)]
  pasteList = [champion,enemy,playerPosition]
  i = 0
  while i < 3:
    #click on which text to edit
    pya.moveTo(locations[i])
    time.sleep(2)
    pya.click()
    time.sleep(2)
    #move to edit
    pya.moveTo(386,198)
    time.sleep(2)
    pya.click()
    time.sleep(2)
    pya.hotkey('ctrl', 'a')
    time.sleep(2)
    clip.copy(str(pasteList[i]))
    time.sleep(2)
    pya.hotkey('ctrl', 'v')
    time.sleep(2)
    i = i+1
    
  button = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\okbutton.png', confidence=.8)
  time.sleep(2)
  pya.moveTo(button)
  time.sleep(2)
  pya.click()
  time.sleep(2)
  screenshot = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\screenshotbutton.png', confidence=.8,region=(1790,506,1831,573))
  time.sleep(2)
  pya.moveTo(screenshot)
  time.sleep(2)
  pya.click()
  time.sleep(2)
  close = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\closebutton.png', confidence=.8)
  pya.moveTo(close)
  time.sleep(2)
  pya.click()
  time.sleep(2)
  pya.moveTo(1897,14)
  time.sleep(2)
  pya.click()
  time.sleep(2)
  #clicking no button (to not save)

  j=0
  while j == 0:
    no = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\nobutton.png', confidence=.8)
    if no:
        j = 1
        print('exiting filmora')
        time.sleep(2)
    else:
        time.sleep(2)
        print('waiting to exit filmora')
  
  pya.moveTo(no)
  time.sleep(2)
  pya.click()
  time.sleep(2)
  print('thumbnail finished')






def uploadVideo(playerPosition,regionLetters,highestKDA,finalInfo,enemyNumber,matchNumber,playerNumber):
  #title - region, champion, enemy champion, rank, patch, KDA, player name
  print("uploading video now")
  champion = finalInfo['info']['participants'][playerNumber]['championName']

  if playerPosition == 'MIDDLE':
    playerPosition = 'Mid'

  if champion == 'AurelionSol':
    champion = 'Aurelion Sol'
  elif champion == 'ChoGath':
    champion = 'Cho\'Gath'
  elif champion == 'DrMundo':
    champion = 'Dr. Mundo'
  elif champion == 'KaiSa':
    champion = 'Kai\'Sa'
  elif champion == 'KhaZix':
    champion = 'Kha\'Zix'
  elif champion == 'KogMaw':
    champion = 'Kog\'Maw'
  elif champion == 'LeeSin':
    champion = 'Lee Sin'
  elif champion == 'RekSai':
    champion = 'Rek\'Sai'
  elif champion == 'TahmKench':
    champion = 'Tahm Kench'
  elif champion == 'TwistedFate':
    champion = 'Twisted Fate'
  elif champion == 'VelKoz':
    champion = 'Vel\'Koz'
  elif champion == 'XinZhao':
    champion = 'Xin Zhao'


  enemy = finalInfo['info']['participants'][enemyNumber]['championName']

  playerId = finalInfo['info']['participants'][0]['summonerId']

  preRank = watcher.league.by_summoner(regionLetters,playerId)
  
  rank = preRank[0]['tier']

  lowerRank = rank.lower()

  playerPosition = playerPosition.lower()

  playerPosition = playerPosition.capitalize()

  if playerPosition == 'Utility':
    playerPosition = 'Support'
  
  patch = (str(finalInfo['info']['gameVersion']))
  patch = re.search('\d{2}.\d+',patch)
  patch = patch.group(0)

  regionLetters = re.sub('\d', '', regionLetters)

  nameCredit = finalInfo['info']['participants'][enemyNumber]['summonerName']


  thumbnailMaker(champion,enemy,playerPosition,lowerRank,regionLetters)

  #getting latest video
  list_of_files = glob.glob('D:\\leagueVideos\\*') # * means all if need specific format then *.csv
  videoPath = max(list_of_files, key=os.path.getctime)
  videoName = videoPath.replace(r'D:\\leagueVideos\\', '')
  #getting latest thumbnail
  list_of_files = glob.glob(r'C:\Users\YOUR_USERNAME\Documents\Wondershare\Wondershare Filmora\Snapshot\*') # * means all if need specific format then *.csv
  tnPath = max(list_of_files, key=os.path.getctime)
  thumbnailName = tnPath.replace('D:\\leagueVideos\\', '')

  title = (str(champion)+ ' ' + str(playerPosition) + ' vs ' + str(enemy) + ' - ' + str(regionLetters).upper() + ' ' + str(lowerRank).capitalize() + ' Tier - Patch ' + str(patch) + ' (' + str(float(playerNumber)) + ' KDA)')

  description = 'Subscribe for more content! New League of Legends replays released daily!\n\n' + str(title) + '\n\nCredit for this gameplay goes to: ' + str(nameCredit +'\n\n\nLeague of Legends replay high KDA challenger master diamond champion KR NA EUW montage')

  keywords = ['League','of','Legends','League of Legends','gameplay','12.10','patch',str(rank),str(champion),str(enemy),str(regionLetters)]
  #beginning video upload
  # loggin into the channel
  url = 'https://studio.youtube.com/channel/YOUR_CHANNEL_ID'
  webbrowser.open(url)
  time.sleep(4)

  button = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\uploadvideos.png', confidence=.8)
  pya.moveTo(button)
  time.sleep(2)
  pya.click()#
  time.sleep(2)

  button = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\selectfiles.png', confidence=.8)
  pya.moveTo(button)
  time.sleep(2)
  pya.click()#
  time.sleep(2)

  pya.moveTo(610,50)#paste path to videos
  time.sleep(2)
  pydirectinput.click()#
  time.sleep(1)
  clip.copy(r'D:\leagueVideos')
  time.sleep(1)
  pya.hotkey('ctrl','v')
  time.sleep(1)
  pya.press('enter')
  time.sleep(1)

  pya.moveTo(235,180)
  time.sleep(2)
  pydirectinput.doubleClick()#
  time.sleep(2)

  pya.moveTo(605,395)#title
  time.sleep(2)
  pydirectinput.click()#
  time.sleep(2)
  clip.copy(title)
  time.sleep(1)
  pya.hotkey('ctrl','v')
  time.sleep(1)
  

  pya.moveTo(600,490)#desc
  time.sleep(2)
  pydirectinput.click()#
  time.sleep(2)
  clip.copy(description)
  time.sleep(1)
  pya.hotkey('ctrl','v')
  time.sleep(1)

  pya.moveTo(592,763)#upload tn
  time.sleep(2)
  pydirectinput.click()#
  time.sleep(2)

  pya.moveTo(577,47)#paste path to tn
  time.sleep(2)
  pydirectinput.click()#
  time.sleep(1)
  clip.copy(r'C:\Users\YOUR_USERNAME\Documents\Wondershare\Wondershare Filmora\Snapshot')
  time.sleep(1)
  pya.hotkey('ctrl','v')
  time.sleep(1)
  pya.press('enter')
  time.sleep(1)

  pya.moveTo(226,177)#area to click on image
  time.sleep(2)
  pydirectinput.doubleClick()#
  time.sleep(2)

  button = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\nextbutton.png', confidence=.8)
  pya.moveTo(button)
  time.sleep(2)
  pya.click()#move to victory buton
  time.sleep(1)
  pya.click()
  time.sleep(1)
  pya.click()
  time.sleep(1)

  button = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\private.png', confidence=.8)
  pya.moveTo(button)
  time.sleep(2)
  pya.click()#move to victory buton
  time.sleep(2)

  button = pya.locateOnScreen('C:\\Users\\YOUR_USERNAME\\Pictures\\save.png', confidence=.8)
  pya.moveTo(button)
  time.sleep(2)
  pya.click()#move to victory buton
  time.sleep(2)

  time.sleep(30)

  folder = r'C:\Users\YOUR_USERNAME\Documents\Wondershare\Wondershare Filmora\Snapshot'
  for filename in os.listdir(folder):
      file_path = os.path.join(folder, filename)
      try:
          if os.path.isfile(file_path) or os.path.islink(file_path):
              os.unlink(file_path)
          elif os.path.isdir(file_path):
              shutil.rmtree(file_path)
      except Exception as e:
          print('Failed to delete %s. Reason: %s' % (file_path, e))

  folder = r'D:\leagueVideos'
  for filename in os.listdir(folder):
      file_path = os.path.join(folder, filename)
      try:
          if os.path.isfile(file_path) or os.path.islink(file_path):
              os.unlink(file_path)
          elif os.path.isdir(file_path):
              shutil.rmtree(file_path)
      except Exception as e:
          print('Failed to delete %s. Reason: %s' % (file_path, e))


  
    

####################begin main bit
while True:
  findMatch()
  matchNumber,regionLetters,batLetters = decodeMatchId() #get match id from copied url
  print(regionLetters)
  finalInfo = matchDetails(matchNumber,regionLetters)#getting the actual details of match
  highestKDA,playerNumber=calculateKDA(finalInfo)#calculates highest KDA player 
  kda,playerPosition,teamColor = playerDetails(highestKDA,playerNumber,finalInfo)#gettings details of best player
  runningReplay(matchNumber,batLetters)
  enemyNumber = replayControls(teamColor,playerNumber)
  uploadVideo(playerPosition,regionLetters,highestKDA,finalInfo,enemyNumber,matchNumber,playerNumber)#uploads video


  print(">>>>>>>>>>FINISHED - MOVING TO NEXT VIDEO<<<<<<<")

  #os.remove('C:\\Users\\YOUR_USERNAME\\Documents\\pythonfiles\\thumbnail\\videothumbnail.jpg')

# champion = "Vex"
# enemy = "Brand"
# playerPosition = "TOP"
# lowerRank = "grandmaster"
# batLetters = 'EUW'

# thumbnailMaker(champion,enemy,playerPosition,lowerRank,batLetters)



















