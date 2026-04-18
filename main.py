import pgzrun

WIDTH=1000
HEIGHT=700
score=0
skipped=0

marquee_box=Rect(0,0,1000,100)
question_box=Rect(50,130,900,150)
time_box=Rect(800,300,150,150)
skip_box=Rect(800,460,150,220)
ans_box=Rect(50,335,345,135)
ans_box2=Rect(415,335,345,135)
ans_box3=Rect(50,520,345,135)
ans_box4=Rect(415,520,345,135)

game=False

questions_filename="Quiz_master/questions.txt"

time_left=5

questions=[]

answers=[ans_box,ans_box2,ans_box3,ans_box4]

def draw():  
    screen.fill("black")
    screen.draw.filled_rect(marquee_box,"Black")
    screen.draw.filled_rect(question_box,"Pink")
    screen.draw.filled_rect(time_box,"Blue")
    screen.draw.filled_rect(skip_box,"dark green")
    screen.draw.filled_rect(ans_box,"orange")
    screen.draw.filled_rect(ans_box2,"orange")
    screen.draw.filled_rect(ans_box3,"orange")
    screen.draw.filled_rect(ans_box4,"orange")
    screen.draw.textbox("Welcome to Quiz Master",marquee_box,color="White")
    screen.draw.textbox(question[0],question_box)
    screen.draw.textbox("Skip",skip_box,color="Black")
    screen.draw.textbox(str(time_left),time_box,color="white")
    
    if game==True:
        screen.fill("black")
        screen.draw.text("Score:{} ".format(score),center=(500,350),color="White",fontsize=40)
        screen.draw.text("Skipped:{}".format(skipped),center=(500,390),color="White",fontsize=40)
        

    index=1


    for ans in answers:
        screen.draw.textbox(question[index],ans,color="black")
        index=index+1

        
def count_down():
    global question
    global time_left 
    if time_left:
        time_left=time_left-1
    else:
        if questions:
            question= read_next_question()
            time_left=5
        else:
            game_over()

        
clock.schedule_interval(count_down,1)

    


def on_mouse_down(pos):
    global skipped
    global score
    global question
    global time_left
    index=1
    for ans in answers:
        if ans.collidepoint(pos):
            if index==int(question[5]): 
                score=score+1
                time_left=5
                if questions:
                    question=read_next_question()
                else:
                    game_over()

        index=index+1
    
    if skip_box.collidepoint(pos):
        if questions:
            question=read_next_question()
            skipped=skipped+1
            time_left=5
        else:
            game_over()


def game_over():
    global question
    global game
    game=True
    question=["","","","","",5]


    

def move():
    marquee_box.x=marquee_box.x-6
    if marquee_box.right<0:
        marquee_box.x=1000



def update():
    move()


def read_question():
    q_file=open(questions_filename,"r")
    for question in q_file:
        questions.append(question)
    
    print(questions)
    q_file.close()

read_question()

def read_next_question():
    return questions.pop(0).split(",")

    
question=read_next_question()











pgzrun.go()