//write a java program using a switch statement to perform addition,subtraction,multiplication or division on two numbers based on the users operator choice.
import java.util.Scanner;
class switchcase
{
    public static void main(String args[])
    {
    
        Scanner sc=new Scanner(System.in);
        System.out.println("Enter two numbers:");
        int a=sc.nextInt();
        int b=sc.nextInt();
        System.out.println("Enter your choice:");
        int choice=sc.nextInt();

        switch(choice)
        {
            case 1:
               
               System.out.println("Sum="+(a+b));
               break;
            case 2:
          
               System.out.println("Difference="+(a-b));
               break;
            case 3:
           
                System.out.println("Multiplication="+(a*b));
                break;
            default:
                System.out.println("Invalid operator");   
        }
        sc.close();
    }

}