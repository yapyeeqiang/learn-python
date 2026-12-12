num = 1

match num:
    case 0:
        print("Zero")
    
    case _ if num > 0:
        print("Positive")
    
    case _ if num < 0:
        print("Negative")