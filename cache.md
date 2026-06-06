


we have asourses table 



user  goes  t oa course website 


we call this victorcodescourses website 


in this website there are three course 
in the hompeage 


course has this details 


 course 
    thumbnail  ---- cdn 
    name  --- fethed from course table 
    prices  ---  fetched from     well price kekeps on changing as its based on   geograhical location and currencies  so we bned a n  table for this Prices 

    dicounted prices        comes from Prices 
    imp sections of the course  comes from course info


In order t oshow the   above three course we are hititn

3 courses and 1 cdn



so suppose we have 10,000 users  DAILY ACTIVE USERS 

WE ARE GOING T OHIT DATABASE AND DNS  10 000 TIMES 


IF OCURSE WERE 6 

10 000 dAILY ACTIVE USERS   GET  *  6   ===  60 000 REQUESTS 
AND FROM THE    6 COURSE WE GET INFORAMTION FROM    4 TABLES 


 60 000 *  4  240 000 REQUESTS 
 sO FOR EVERY ONE USER  WE ARE HITTING 24  REQUESTS 

 This will add altency to our home page 


 Latency will affect our business 



 Cache is nothing but a memory storage 


 Helps in loading resources faster 

 So we can store  our information on our backend  or our frontend  instead of repettetively  hiitng our database 


CLIENT SIDE CACHE  

SERVER SIDE CACHE 

DATABASE 
WAL 
DB CAHE









How to impliemnt   cache  in real world 



Cache hit 
request frontend t obackend 

whenever we  get data in cahhe   that  is cahe hit scenario 




cache miss
and if hte data we ae trying to get is not in cache  this is called cache miss 

TTL
For how long the data is going to be in the cache


How do we store data in cache 

KEY VALUE FORM AND TTL 
WHEN  TIME EXPIRE THE RECORD IS REMOVED FROM CACHE







CACHE STRATEGIES 
RTC 
Read throgh Cache
Server === backend == cache    db

We are only going to read the cache and if and only if the value we are reading is not present in    the cahe will we read the database 


For write . we are not going to write any thing to ur cahe   . but t write is to the DB directly 


Case 1 :
cache hit 


case 2:
cache miss :
ask db :
fetch infor 
return  the  data 
this will be slower 
Will we update our cache 




WTC
Client ===  backend === cache  == =db 


 when we write   backend cache  and hten db
 we write  to cahe first 
 our cahe is always updated wit haltest values 
can be used with stock values where   we want alsways t oseeth altest data 



WAC
  write 
  backend writed direclty to database no cahe is incolved 


  read 
  read     always from cache .. cache hit ... if cache miss cache will call db  and it will update the value in the cache first and hten it will reurn the data 


  used in X 

  user create tweets 
  user trying to access tweet
  


Write back cache 
when wring our data we don ot care about consistency much 

we care about speed 
Async process
Eg 
when wirting data 
we write into cache and  then  we leave cahe to update the  database later 
this is an async process   and   we are likely to experice errors  wring  may fail so  we have to be prepared to ahbnle this kind os situation 


When  reading  cahe hit... if cache  miss  we have cache get data from db update the db  update cache and return the   data to hte  backkend 


We use in  a high wirte traffic 
eg swiggy
At a particular time we may be hanling multiple orders 
with multiple status and status keeps on changing 
Instead of saving all data changes in our database 
we choose to save in cache as order status keeps on changing
and  users will be served with the latest information as they are reading from the same  table 



Cache eviction policy 


LRU
least recent used 
date that is not used recently will be eveicted from our cache 
Apple  = >  


MRU
Most recently used 
delete the data 
why 
when we apply ap articualr coupon 
and whe n you apply the coupon  then we do not need that coupon agian 
so we remove it 
\
in steraming applciaiotn eg   when watching a movie     lets sya     euphoria s4 ep 7 from time line  minute 0  to 5 minutes the frames get loaded and then on fininshing we call the next frami t only makes sense to remove the frames that we have watched from   the    cache as they will not be cleed again




LFU
least frequently used 
Today i open  and search for plant 
i purchase a lot fo gatgets 
i purchase a lot of  books 
plant will be removed as per LFU


FIFO
SUPPOSE WE HAVE ASSIGNED SOMETHING IN CAHE  WE ARE GOING T OREMOVE THE FIRST HING THAT WAS EDDED 


LIFO 
LAST INSERTED IS EVICTED FIRST 
FOR EXAMPLE THE CAHE HAS A MEMEORY OF 180 MD AND ITS FULL  . 
WHAT DO WE DO   WE REMOVE HTE LAST ADDED SO THAT HTE CAHE HAS SPACE FOR ADDITONAL IFORAMTION






