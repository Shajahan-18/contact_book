import java.util.Date;
import java.text.SimpleDateFormat;

public class DigitalClock {

    public static void main(String[] args) {

        SimpleDateFormat sdf = new SimpleDateFormat("HH:mm:ss");

        Thread t = new Thread(() -> {

            while (true) {

                Date date = new Date();

                String time = sdf.format(date);

                System.out.print("\rCurrent Time: " + time);

                try {
                    Thread.sleep(1000);
                }
                catch (InterruptedException e) {
                    System.out.println("Clock stopped.");
                    break;
                }
            }
        });

        t.start();
    }
}
