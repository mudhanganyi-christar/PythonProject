name =  (input( " enter my name: " ))
subject = (input( " enter my subject: "))
mark = int (input(" enter my mark: "))
if mark >= 80 :
    print ( " excellent " + name + " you scored " + str (mark) + " in " + subject + " you got an A ")
elif mark >= 60 :
    print (" well done " + name + " you scored " + str (mark) + " in " + subject + " you got a B ")
elif mark >= 50 :
    print (" good " + name + " you scored " + str (mark) + " in " + subject + " you got a C")
elif mark >= 40 :
    print (" well tried " + name + " you scored " + str (mark) + " in " +  subject + " you got D ")
elif mark >= 30 :
    print (" fail " + name + " you scored " + str (mark) + " in " + subject + " you got an E")
else : 
    print (" ungraded " + name + " you scored  " + str (mark) + " in " + subject + " you got a U")

  