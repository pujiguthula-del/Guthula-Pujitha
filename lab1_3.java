//Check whether a given number is Amstrong or not

import java.util.Scanner;
import java.lang.Math;
class lab1_3
{
public static void main(String args[])
{
  int r,sum=0;
  Scanner Sc=new Scanner(System.in);
  System.out.print("Enter n value::");
  int n=Sc.nextInt();
  int tmp=n,count=0;
  while(n>0)
  {
    r=n%10;
    count++;
    n=n/10;
  }
  n=tmp;
  while(n>0)
  {
    r=n%10;
    sum+=Math.pow(r,count);
    n=n/10;
  }
  if (tmp==sum)
    System.out.println(tmp+" is Armstrong");
  else
    System.out.println(tmp+" is not Armstrong");
}
}

     
