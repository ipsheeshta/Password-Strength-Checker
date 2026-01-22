import string
import getpass
def check_pwd():
 password = getpass.getpass("Enter Password: ")
 strength =0
 remarks= ''
 lower_count= upper_count= num_count= ws_count=sc_count =0

 for char in list(password):
  if char in string.ascii_lowercase:
   lower_count+=1
  elif char in string.ascii_uppercase:
   upper_count+=1
  elif char in string.digits:
   num_count +=1
  elif char==" ":
   ws_count+=1
  else:
   sc_count+=1

 if lower_count>=1:
  strength +=1
 if upper_count>=1:
  strength +=1
 if num_count>=1:
  strength +=1
 if ws_count>=1:
  strength +=1
 if sc_count>=1:
  strength +=1   

 if strength <=1:
  remarks="Password is too weak"
 if strength <=4 and strength >1:
  remarks="Not too Strong, can be stronger"
 if strength==5 :
  remarks="Strong enough! "
 else:
  remarks= "Super Strong password, good job!!!"

 print(f"Your password strength is {strength}. \n {remarks}") 

 





  
 
 
  
  