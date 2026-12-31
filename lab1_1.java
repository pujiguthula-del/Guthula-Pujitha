class lab1_1
{
public static void main(String args[])
{
  Boolean flag;
  int j;
  for(int i=2;i<=100;i++)
  {
    for(flag=true,j=2;j<=i/2;j++)
    {
      if(i%j==0)
      {
       flag=false;
       break;
     }
    }
if (flag)
    System.out.print(i+" ");
  }
 }
}