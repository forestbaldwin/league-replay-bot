# League Replay Bot

This is a python script I wrote in 2022 that ran a YouTube channel on its own. 
Every loop, it finds a high KDA league of legends match, records the best player, makes the thumbnail and uploads the video

![Videos the bot recorded and uploaded](images/leaguevideos.png)

## How it works

1. Opens the league of graphs website, picks a random high kda master tier or above replay from NA, EUW or KR servers and downloads it
2. Uses the match ID, pulled from the URL with regex, then uses the riot API to get the full match data.
3. Finds which of the 10 players had the best kda
4. Launches replay, keeps checking on the league clients local API address to tell when game has started
5. locks camera to that player, applies certains stats on screen and records until game has finished
6. automatically builds a thumbnail on filmora
7. Finally uploads the video to youtube with a custom generated title and description for each video. Cleans up temp files, restarts process.



## Video examples

[Youtube](https://www.youtube.com/channel/UCgFVzC-2kSntOFnf3Mj1MRg)



This project isn't endorsed by Riot Games and doesn't reflect the views or opinions of Riot Games or anyone
officially involved in producing or managing Riot Games properties. Riot Games and all associated properties
are trademarks or registered trademarks of Riot Games, Inc.