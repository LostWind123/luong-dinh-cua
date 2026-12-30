import Vision
import AppKit
let args = CommandLine.arguments
for path in args.dropFirst() {
  autoreleasepool {
    guard let img = NSImage(contentsOfFile: path), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { return }
    let r = VNRecognizeTextRequest(); r.recognitionLevel = .accurate; r.recognitionLanguages = ["vi-VT"]; r.usesLanguageCorrection = true
    try? VNImageRequestHandler(cgImage: cg).perform([r])
    let W = Double(cg.width), H = Double(cg.height)
    var out: [[String: Any]] = []
    for o in r.results ?? [] { if let t = o.topCandidates(1).first { let b = o.boundingBox
      out.append(["t": t.string, "c": t.confidence, "x": Int(b.minX*W), "y": Int((1-b.maxY)*H), "w": Int(b.width*W), "h": Int(b.height*H)]) } }
    let d = try! JSONSerialization.data(withJSONObject: ["f": path, "l": out], options: [.withoutEscapingSlashes])
    print(String(data: d, encoding: .utf8)!)
  }
}
