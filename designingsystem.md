



VIDEO STREAMING APPLICAITON
        YOUTUBE  , NETFLIX , GOOGLE MEET 


rEQUIREMENTS 
WE DON OT CARE ABUT LOGIN
REVIEWA 



wHAT WE NEED TO NLY KNOW IS  HOW ARE VIDEOS PROCEECCED FROM ONE DEVICE TO THE NEXT 


GETTING VIDEO FROM CLIENT SSYTEM FROM SERER TO THE  NEXT SYSTEM 

Vidoes is collection of images t ocreate a video 
FPS  30 AND  60 
iN ONE SECOND  VIDO  3 0 IMAGES 

SIZOE OF 60 FPS WILL BE MRE BUT SOMOTHNESS WILL BE HIGHER ALSO 


1 HOUR  2GB  
Download 2gb
latecy added  



Network 
TCP 
TCP maintains a sequece of things 

RTMP 
REAL TIEM MESSAGING PROTOCOL 
RTSP Real time streaming protocol


divide vidoe t osegments 

client  will push the    videos  segments  one by one based on network 


sTREAM IN A BETTER WAY 

We are donloading in parts 


FPS 


RESOLUTION
4K 
HD
720P
144P


1 HOUR 2GB
1S  0.28MB


4K  4GB RECORDIGN     STTING NOT DOING MUCH
    8GB

    16GB  GO OUTSIDE 

TV 
LAPTOP
TV


WE DO NOT WANT  4K QUALITY  IN EVERYTHING 

WE CANSWITCH BASED ON REQUIREMENT  EG IN  LAPTPOP HP 


Adaptive butrate streaming 
300 mbs 


10mbs 
we can check network bandwidth 
Youtube keep swithching netwrk based on network bandwidth   


Network through put is  greater thatn bitrate we cansqwithc to better qulITY

cOMPNENTS 

TO SUE 

CDN where actual data is uplaoded 
SERVER == CDN --- TRANSOFRMATIONSERVICE  --- queue  message 

messge queue 
    worker 1 hd
    worder 2 4k
    worker 3 720p


Message  quueue   ----- cdn -- - server  --- client 





Maths 
source video  50 gb
                20 minutes 
                20*60  1200 sec -- 1200 segments 

                RED 
                4K  50GB/1200  = 41.5MB
                1060P 20GB/1200 =16.6 MB
                720P 10GB/1200 


                SIZE OF ONE SEGEMNT 72MB


we should take care our users  
How many isers are going  to see the video 




100 USERS 87.5GB 
WAHT ABOUT 100 000 USERS 




What about  caching 
caching can be done  in  browser level and also in     CDN level 



