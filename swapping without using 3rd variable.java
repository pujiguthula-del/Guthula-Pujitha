import java.util.Scanner
class swap
{
    public static void main(String args[])
    {
        Scanner sc=new Scanner(System.in);
        System.out.println("Enter the values of a and b ::");
        int a=sc.nextInt(),b=sc.nextInt(),tmp;

        System.out.println("Before Swapping...");
        System.out.println("a is "+a+" and b is "+b);

        a=(a+b)-(b=a);
        System.out.println("After Swapping...");
        System.out.println("a is "+a+" and b is "+b);
    }
}
