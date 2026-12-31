//sorting numbers
import java.util.Scanner;
class lab1_4
{
    public static void main(String args[])
    {
        Scanner sc=new Scanner(System.in);
        System.out.printf("Enter the size  of an array:");
        int size=sc.nextInt();
        int a[]=new int[size];
        System.out.print("Enter "+size+" values::");
        for(int i=0;i<a.length;i++)
            a[i]=sc.nextInt();
        for(int i=0;i<a.length;i++){
            for(int j=0;j<a.length-1;j++){
                if(a[j]>a[j+1])
                     a[j]=(a[j]+a[j+1]-(a[j+1]=a[j]));
            }
        }           
        System.out.println("After sorting the values::");
            for(int i=0;i<a.length;i++)
                System.out.printf(a[i]+" ");    
    }
}