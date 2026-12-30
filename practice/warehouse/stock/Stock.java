import java.security.MessageDigest;
import javax.crypto.Cipher;

/** The stock of the warehouse. Made up for practice: scan it, nobody has to run it. */
class Stock {
    /** The number under a bar code. */
    static byte[] label(byte[] item) throws Exception {
        return MessageDigest.getInstance("SHA-256").digest(item);
    }

    /** The file that goes to a supplier every night. */
    static Cipher supplierFile() throws Exception {
        return Cipher.getInstance("AES/CBC/PKCS5Padding");
    }
}
