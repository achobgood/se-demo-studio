// Read the scan codes (QR and others) in pictures with what macOS already has. One line per code: file name, tab, content.
// usage: xcrun swift lib/scan_code.swift frame1.jpg frame2.jpg ...   (lib/final_check.py calls it)
import Foundation
import ImageIO
import Vision
for path in CommandLine.arguments.dropFirst() {
  guard let source = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
        let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else { fputs("cannot read \(path)\n", stderr); exit(1) }
  let request = VNDetectBarcodesRequest()
  do { try VNImageRequestHandler(cgImage: image).perform([request]) } catch { fputs("\(error)\n", stderr); exit(1) }
  for code in request.results ?? [] { if let text = code.payloadStringValue { print("\((path as NSString).lastPathComponent)\t\(text)") } }
}
