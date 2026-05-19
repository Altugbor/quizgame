import pgzrun
import random
questions=[]
timer=10
WIDTH=820
HEIGHT=600
qnumber=0
qbox=Rect(20,100,620,150)
timerbox=Rect(650,100,150,150)
qubox1=Rect(20,260,300,150)
qubox2=Rect(340,260,300,150)
qubox3=Rect(20,420,300,150)
qubox4=Rect(340,420,300,150)
skipbox=Rect(650,260,150,310)
answerboxes=[qubox1,qubox2,qubox3,qubox4]
game=True
def draw():
    screen.fill("cyan")
    screen.draw.filled_rect(qbox,"green")
    screen.draw.filled_rect(timerbox,"blue")
    screen.draw.filled_rect(qubox1,"black")
    screen.draw.filled_rect(qubox2,"black")
    screen.draw.filled_rect(qubox3,"black")
    screen.draw.filled_rect(qubox4,"black")
    screen.draw.filled_rect(skipbox,"green")
    screen.draw.textbox("skip",skipbox,color="blue")
    screen.draw.textbox(question[0].strip(),qbox,color="blue")
    screen.draw.textbox(question[1].strip(),qubox1,color="blue")
    screen.draw.textbox(question[2].strip(),qubox2,color="blue")
    screen.draw.textbox(question[3].strip(),qubox3,color="blue")
    screen.draw.textbox(question[4].strip(),qubox4,color="blue")
    screen.draw.textbox(str(timer),timerbox,color="black")
    print(question)
    if game==False:
        screen.fill("red")
def updatetime():
    global timer
    timer=timer-1
def on_mouse_down(pos):
    index=1
    for answer_box in answerboxes:
        print(answer_box)
        if answer_box.collidepoint(pos):
            if index is int(question[5]):
                correctanswer()
            else:
                gameover()
        index=index+1
def gameover():
    global timer,game
    timer=0        
    game=False
def correctanswer():
    print("correct!")
    global question,timer,questions
    if questions:
        question=nextquestion()
        timer=10
    else:
        gameover()
def loadquestions():
    file=open("quiz.txt","r")
    for i in file:
        questions.append(i)
def nextquestion():
    global questions,qnumber,question
    qnumber+=1
    return questions.pop(0).split(",")
loadquestions()
question=nextquestion()
clock.schedule_interval(updatetime,1)
print(questions)
pgzrun.go()