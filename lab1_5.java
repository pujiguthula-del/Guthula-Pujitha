//Find maximum and minimum number in an array
import java.util.Scanner;
class lab1_5
{
    public static void main(String args[])
    {
        Scanner sc=new Scanner(System.in);
        System.out.printf("Enter the size of an arrray:");
        int size=sc.nextInt();
        int a[]=new int[size];
        System.out.printf("Enter "+size+" values:");
        for(int i=0;i<a.length;i++)
            a[i]=sc.nextInt();
        int min,max;
        min=max=a[0];
        for(int i=1;i<a.length;i++)
        {
            if(a[i]>max)
                max=a[i];
            if(a[i]<min)
                min=a[i];
        }
        System.out.println("Max num is "+max+"\nMin num is "+min);
    }
}