API 

Applciation Programming  Interface 


Movies 

Movie box 
t

TYPES OF API

REST 
respresentaion state transfer 


why 
easy 
ability to amintain a large amount of data 
Use JSON

other types 

SOAP 
SIMPLE OPJECT ACCESS PROTOCOL
USE xml 



Middle ware applicaio n can be used to cnver the data from XML TO SOAP



GraphQl
I will provde a single endpoint and from that endpoint  different queries can  be aaccessed 



GRPC

RPC  REMOTE PROCEDURAL CALL 
USE XML and JSON 


iS SMALLER IN SIZE AND FASTER TO TRANSFER 

In  microservices 



websockets 

Realtime connections 










REST FUL APIS 


In Rest we use JSON


Array 
and 
Object 


Endpoint and path

Why do we use api/v1/resource

api/v1
resource stands for coupon




method  --- GET , POST ,  

we can ahve nested relationship in api

eg when we have 

users 
blogs 
comments 

we can use  this  kind of nesting 


Url approach is re commented whern there is 


GET 
/blog/



GET ALL COMMENTS ASSOCIAED WITH THE BLOG
GET 
/blog/{id}/coommets 


get all users     who made comments 

/users/{id}/comments 



its not recommendde to put hte id in the body 
eg when fetching comments 

/comments 

{
    "postId":123,


}


When do we go for body approach 

When we are trying to fileter data 


Nesting vs filtering  relationship 

clear relationship nesting 

complex 
Filtering 
Pagination


when  do we do this  /comments? postid=123


how do we pass data t othe path 

path 
....

 PASS UNIQUE ID OR SLUG 
URL IS NORMALLY ADDRESSED INTERMS OF PRULAL

Query parameter 
.....
filtering or sorting 
scrolling through blogs 
blogs?sort=asc
blogs?q=java
will return list of books returning java
We can not pass any sentitive inforamtinin query paramater 


body
when inforamtion is confidential 
eg in login 
{
    username :"avv",
    userid:"123"
}





So we have xml json and  toon


https://toonformat.dev/


user
  name Victor
  skills python, js



  INSTEAD OF json which looks like this 
  {
  "user": {
    "name": "Victor",
    "skills": ["python", "js"]
  }
}


THe goals is to save on   
So reducing tokens means:

✔️ Lower cost
✔️ More context space
✔️ Faster inference
✔️ More data in prompt window




API STRUCTURE 


POST == METHOD  /API/V1/REGISTER  == PATH  
CONTENTTYPE APPLCIATION/JSON ,XML ,TOON -== METADATA 
BODY {
    "name":"Victory Kimathi ",
    "Age":18
}



Responses 
        200 ok
        201 new entity created in database 
        204 everything is fine   but i ahve no respose body to give 
        301 redirects indicated a permant redirect 
        302 temporary   redirect 
        400 bad request 
        401 Unauthoired
        403 forbidden 
        404 page not found 
        500 internal server error 



Response body
        Array
        object 
        Nested object


        An array is not recommended 
        Objects are recommended 
















