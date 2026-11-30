import java.lang.classfile.*;
import java.lang.classfile.attribute.*;
import java.lang.classfile.instruction.*;
import java.lang.constant.*;
import java.nio.file.*;
import java.util.*;
import java.util.zip.*;
import java.io.*;

public class Extract {
	static boolean isMc(String n) { return n.startsWith("net/minecraft/") || n.startsWith("com/mojang/"); }

	public static void main(String[] a) throws Exception {
		// a[0]=holder jar (forge dev 1.20.4), a[1]=minecraft 26.2 jar, a[2]=out tsv
		Map<String, Set<String>> mc = new HashMap<>(); // class -> members "m:name:desc" / "f:name:desc"
		Map<String, List<String>> supers = new HashMap<>();
		try (ZipFile z = new ZipFile(a[1])) {
			for (var e : Collections.list(z.entries())) {
				if (!e.getName().endsWith(".class")) continue;
				ClassModel cm = ClassFile.of().parse(z.getInputStream(e).readAllBytes());
				String cn = cm.thisClass().asInternalName();
				Set<String> s = new HashSet<>();
				cm.methods().forEach(m -> s.add("m:" + m.methodName().stringValue() + ":" + m.methodType().stringValue()));
				cm.fields().forEach(f -> s.add("f:" + f.fieldName().stringValue() + ":" + f.fieldType().stringValue()));
				mc.put(cn, s);
				List<String> sup = new ArrayList<>();
				cm.superclass().ifPresent(c -> sup.add(c.asInternalName()));
				cm.interfaces().forEach(i -> sup.add(i.asInternalName()));
				supers.put(cn, sup);
			}
		}
		PrintWriter out = new PrintWriter(a[2]);
		int total = 0, ok = 0, missingClass = 0;
		try (ZipFile z = new ZipFile(a[0])) {
			for (var e : Collections.list(z.entries())) {
				String n = e.getName();
				if (!n.startsWith("org/mtr/mapping/holder/") || !n.endsWith(".class")) continue;
				ClassModel cm = ClassFile.of().parse(z.getInputStream(e).readAllBytes());
				String holder = cm.thisClass().asInternalName();
				for (MethodModel m : cm.methods()) {
					boolean mapped = m.findAttribute(Attributes.runtimeVisibleAnnotations()).map(ra -> ra.annotations().stream().anyMatch(an -> an.className().stringValue().endsWith("MappedMethod;"))).orElse(false);
					if (!mapped) continue;
					String mname = m.methodName().stringValue();
					String mdesc = m.methodType().stringValue();
					CodeModel code = m.code().orElse(null);
					String target = "-";
					if (code != null) {
						List<String> hits = new ArrayList<>();
						for (CodeElement ce : code) {
							if (ce instanceof InvokeInstruction ii && isMc(ii.owner().asInternalName()))
								hits.add((ii.opcode() == Opcode.INVOKESTATIC ? "S" : "M") + ":" + ii.owner().asInternalName() + ":" + ii.name().stringValue() + ":" + ii.type().stringValue());
							else if (ce instanceof FieldInstruction fi && isMc(fi.owner().asInternalName()))
								hits.add("F" + (fi.opcode().name().startsWith("PUT") ? "P" : "G") + ":" + fi.owner().asInternalName() + ":" + fi.name().stringValue() + ":" + fi.type().stringValue());
						}
						// 主要呼叫：排除 holder wrapper 的 <init>（wrap 結果）與 convert
						List<String> main = new ArrayList<>();
						for (String h : hits) { if (!h.contains(":<init>:") || mname.equals("<init>")) main.add(h); }
						if (main.isEmpty()) main = hits;
						target = main.isEmpty() ? "-" : String.join("|", main);
					}
					boolean retNull = m.findAttribute(Attributes.runtimeVisibleAnnotations()).map(ra -> ra.annotations().stream().anyMatch(an -> an.className().stringValue().endsWith("/Nullable;"))).orElse(false);
					int pc = java.lang.constant.MethodTypeDesc.ofDescriptor(mdesc).parameterCount();
					boolean[] pn = new boolean[pc];
					var pa = m.findAttribute(Attributes.runtimeVisibleParameterAnnotations());
					if (pa.isPresent()) { var lists = pa.get().parameterAnnotations(); for (int i = 0; i < Math.min(pc, lists.size()); i++) pn[i] = lists.get(i).stream().anyMatch(an -> an.className().stringValue().endsWith("/Nullable;")); }
					StringBuilder pns = new StringBuilder(); for (boolean b : pn) pns.append(b ? '1' : '0');
					total++;
					String status = "?";
					if (!target.equals("-")) {
						status = "ok";
						for (String t : target.split("\\|")) {
							String[] p = t.split(":", 4);
							String owner = p[1];
							if (!mc.containsKey(owner)) { status = "noclass"; break; }
							String key = (p[0].startsWith("F") ? "f:" : "m:") + p[2] + ":" + p[3];
							if (!find(mc, supers, owner, key, new HashSet<>())) { status = "nomember"; }
						}
					}
					if (status.equals("ok")) ok++;
					if (status.equals("noclass")) missingClass++;
					out.println(holder + "\t" + mname + "\t" + mdesc + "\t" + target + "\t" + status + "\t" + (retNull ? 1 : 0) + "\t" + pns);
				}
			}
		}
		out.close();
		System.out.println("total=" + total + " ok=" + ok + " noclass=" + missingClass);
	}

	static boolean find(Map<String, Set<String>> mc, Map<String, List<String>> sup, String c, String key, Set<String> seen) {
		if (!seen.add(c)) return false;
		Set<String> s = mc.get(c);
		if (s != null && s.contains(key)) return true;
		for (String p : sup.getOrDefault(c, List.of())) if (find(mc, sup, p, key, seen)) return true;
		return false;
	}
}
