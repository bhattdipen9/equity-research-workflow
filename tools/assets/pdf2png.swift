// Render PDF pages to PNG with macOS PDFKit (no Poppler needed), for visual inspection.
// usage: swift pdf2png.swift in.pdf outdir [scale=1.4] [maxPages=999]
import PDFKit
import AppKit

let args = CommandLine.arguments
guard args.count >= 3, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    print("usage: pdf2png.swift in.pdf outdir [scale] [maxPages]"); exit(2)
}
let outDir = args[2]
let scale = args.count > 3 ? CGFloat(Double(args[3]) ?? 1.4) : 1.4
let maxPages = args.count > 4 ? (Int(args[4]) ?? 999) : 999
try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
let n = min(doc.pageCount, maxPages)
for i in 0..<n {
    guard let page = doc.page(at: i) else { continue }
    let box = page.bounds(for: .mediaBox)
    let size = NSSize(width: box.width * scale, height: box.height * scale)
    let img = NSImage(size: size)
    img.lockFocus()
    NSColor.white.set(); NSRect(origin: .zero, size: size).fill()
    let ctx = NSGraphicsContext.current!.cgContext
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    img.unlockFocus()
    if let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff),
       let png = rep.representation(using: .png, properties: [:]) {
        try? png.write(to: URL(fileURLWithPath: String(format: "%@/page-%02d.png", outDir, i + 1)))
    }
}
print("pages: \(doc.pageCount), rendered: \(n)")
