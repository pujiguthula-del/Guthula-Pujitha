//find the sum of all even terms in the Fibonacci sequence up to the given range N
import java.util.Scanner;
class lab1_2
{
 public static void main(String args[])
 {
   int a=0,b=1,c,sum=0;
   Scanner Sc=new Scanner(System.in);
   System.out.print("Enter the range::");
   int n=Sc.nextInt();
   while(a<=n)
   {
     System.out.print(a+" ");
     if (a%2==0)
         sum=sum+a;
     c=a+b;
     a=b; b=c;
   }
   System.out.println("\nSum of all Even numbers::"+sum);
 }
}