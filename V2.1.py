class Board:
    board=[[" " for x in range(7)] for y in range(6)]               #Coordinates [Y][X]
    @staticmethod
    def free(col:int):
        for i in range(5,-1,-1):
            if Board.board[i][col]==" ":
                return i
        return -1
    
    @staticmethod
    def draw():
        for y in range(0,6):
            for x in range(0,7):
                if Board.board[y][x]==" ":
                    return False
        return True

class Connect:
    @staticmethod
    def Four(col:int,row:int,char:str):
        if Connect.check_col(col,char):
            print("CONNECTED FOUR")
            return True
        elif Connect.check_row(row,char):
            print("CONNECTED FOUR")
            return True
        elif Connect.check_diagonal_left(col,row,char):
            print("CONNECTED FOUR")
            return True
        elif Connect.check_diagonal_right(col,row,char):
            print("CONNECTED FOUR")
            return True
        else:
            return False
    
    @staticmethod
    def check_col(x,char):
        count=0
        for y in range(0,6):
            if Board.board[y][x]==char:
                count+=1
                if count==4:
                    return True
            else:
                count=0
        return False
    
    @staticmethod
    def check_row(y,char):
        count=0
        for x in range(0,7):
            if Board.board[y][x]==char:
                count+=1
                if count==4:
                    return True
            else:
                count=0
        return False
    
    @staticmethod
    def check_diagonal_left(x,y,char):
        count=0
        while y!=0 and x!=0:
            y-=1
            x-=1
        while x<7 and y<6:
            if Board.board[y][x]==char:
                count+=1
                if count==4:
                    return True
            else:
                count=0
            x+=1
            y+=1
        return False
    
    def check_diagonal_right(x,y,char):
        count=0
        while y!=0 and x!=6:
            y-=1
            x+=1
        while x>=0 and y<6:
            if Board.board[y][x]==char:
                count+=1
                if count==4:
                    return True
            else:
                count=0
            x-=1
            y+=1
        return False   


    
    
                

class Application:
    @staticmethod
    def start():
        print("2 players both play by entering the column they want to put their chip in")
        print("player one represented by X")
        print("player two represented by O")
    
    @staticmethod
    def execute():
        
        board=Board.board                                           # Intialises Board
        Application.start()
        play_count=0
        game_over=False

        while not game_over:
            
            if play_count%2==0:
                play_one_status=-1
                while play_one_status == -1:
                    play_one_status=Application.Player1()
                    if play_one_status==1:
                        game_over=True
            
            else:
                play_two_status=-1
                while play_two_status == -1:
                    play_two_status=Application.Player2()
                    if play_two_status==1:
                        game_over=True
            
            if not game_over and Board.draw():
                print("The game has ended in a draw. Thanks for playing.")
                game_over=True
            
            play_count+=1
                    
            for i in board:
                print(i)
    
    @staticmethod
    def Player1():
        col=-1
        while True:
            try:
                col=int(input("enter valid column no. to drop chip: "))-1
                if col>=0 and col<len(Board.board[0]):
                    break
                else:
                    print("invalid")
            except Exception:
                print ("Invalid try again")
        
        status=Application.play("X",col)
        return status
    
    @staticmethod
    def Player2():
        col=-1
        while True:
            try:
                col=int(input("enter valid column no. to drop chip: "))-1
                if col>=0 and col<len(Board.board[0]):
                    break
                else:
                    print("invalid")
            except Exception:
                print ("Invalid try again")
        
        status=Application.play("O",col)
        return status
    
    @staticmethod
    def play(char:str,col:int):
        row=Board.free(col)
        if row==-1:
            return -1
        else:
            Board.board[row][col]=char

            if Connect.Four(col,row,char):
                return 1
            
            else:
                return 0

    
#Main code:
Application.execute()
