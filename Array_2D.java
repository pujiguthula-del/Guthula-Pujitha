import java.util.Scanner;
class Array_2D
{
    public static void main(String args[])
    {
        Scanner sc=new Scanner(System.in);
        int a[][]=new int[3][3];
        System.out.print("Enter the array value:");
        for(int i=0;i<3;i++)
            for(int j=0;j<3;j++)
                a[i][j]=sc.nextInt();
            System.out.println("Array values are::");
            for(int i=0;i<3;i++)
            {
                for(int j=0;j<3;j++)
                    System.out.print(a[i][j]+" ");
                System.out.println();
            }
    }
}