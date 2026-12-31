//Printing ASCII values from A to z
import java.util.Scanner;
class Ascii
{
 public static void main(String args[])
 {
  char ch='A';
  for(ch='A';ch<='z';ch++)
  {
   if(ch>'Z' && ch<'a')
      continue;
   System.out.printf("%2c->%3d",ch,(int)ch);
   if(ch=='z')
      System.out.println();
   }
 }
}
 
