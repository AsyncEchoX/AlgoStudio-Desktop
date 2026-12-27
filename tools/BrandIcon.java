import java.awt.*;
import java.awt.geom.*;
import java.awt.image.BufferedImage;
import javax.imageio.ImageIO;
import java.io.*;
import java.nio.*;
import java.nio.file.*;

/** Reproduce the application's icon from the same line mark used in the desktop toolbar. */
public class BrandIcon {
    static BufferedImage render(int size) {
        BufferedImage img=new BufferedImage(size,size,BufferedImage.TYPE_INT_ARGB);
        Graphics2D g=img.createGraphics();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING,RenderingHints.VALUE_ANTIALIAS_ON);
        g.scale(size/32.,size/32.);
        g.setColor(new Color(0x161f2e));g.fill(new RoundRectangle2D.Double(0,0,32,32,7.3,7.3));
        g.setStroke(new BasicStroke(3.25f,BasicStroke.CAP_ROUND,BasicStroke.JOIN_ROUND));
        Path2D p=new Path2D.Double();
        p.moveTo(5,21);p.lineTo(11.5,9);p.lineTo(21.5,24);p.lineTo(27.5,12);
        p.moveTo(9,16);p.lineTo(21,16);p.lineTo(25.5,7.75);
        g.setColor(new Color(0x42d3b1));g.draw(p);g.dispose();return img;
    }
    public static void main(String[] args)throws IOException{
        int[] sizes={16,24,32,48,64,128,256};
        int bytes=6+16*sizes.length;
        byte[][] images=new byte[sizes.length][];
        for(int i=0;i<sizes.length;i++) {
            var output=new ByteArrayOutputStream();
            ImageIO.write(render(sizes[i]),"png",output);
            images[i]=output.toByteArray();bytes+=images[i].length;
        }
        var out=ByteBuffer.allocate(bytes).order(ByteOrder.LITTLE_ENDIAN);
        out.putShort((short)0).putShort((short)1).putShort((short)sizes.length);
        int pos=6+16*sizes.length;
        for(int i=0;i<sizes.length;i++){
            out.put((byte)sizes[i]).put((byte)sizes[i]).putShort((short)0);
            out.putShort((short)1).putShort((short)32).putInt(images[i].length).putInt(pos);
            pos+=images[i].length;
        }
        for(byte[] image:images)out.put(image);
        Files.write(Path.of("tools/AlgoStudio.ico"),out.array());
        Files.write(Path.of("algo-desktop/src/main/resources/app.png"),images[images.length-1]);
    }
}
