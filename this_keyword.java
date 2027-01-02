class test
{
    int x,y;
    void input(int x,int y)
    {
        this.x=x;
        this.y=y;
    }
    void output()
    {
        System.out.println("First value is::"+x+"\nSecond value is::"+y);

    }
    public static void main(String args[])
    {
        test t=new test();
        t.input(5,6);
        t.output();



    }
}