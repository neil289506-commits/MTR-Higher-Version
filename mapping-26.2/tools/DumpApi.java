import java.lang.classfile.*;
import java.nio.file.*;
import java.util.*;
import java.util.zip.*;
import java.io.*;

public class DumpApi {
	public static void main(String[] a) throws Exception {
		PrintWriter out = new PrintWriter(a[1]);
		try (ZipFile z = new ZipFile(a[0])) {
			for (var e : Collections.list(z.entries())) {
				if (!e.getName().endsWith(".class")) continue;
				ClassModel cm = ClassFile.of().parse(z.getInputStream(e).readAllBytes());
				String cn = cm.thisClass().asInternalName();
				StringBuilder s = new StringBuilder();
				cm.superclass().ifPresent(c -> s.append(c.asInternalName()).append(','));
				cm.interfaces().forEach(i -> s.append(i.asInternalName()).append(','));
				out.println("C\t" + cn + "\t" + s + "\t" + cm.flags().flagsMask());
				cm.methods().forEach(m -> out.println("M\t" + cn + "\t" + m.methodName().stringValue() + "\t" + m.methodType().stringValue() + "\t" + m.flags().flagsMask()));
				cm.fields().forEach(f -> out.println("F\t" + cn + "\t" + f.fieldName().stringValue() + "\t" + f.fieldType().stringValue() + "\t" + f.flags().flagsMask()));
			}
		}
		out.close();
	}
}
