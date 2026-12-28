<p align="center">
  <img src="assets/name.svg" width="36%" alt="Egor Merkushev"><a
    href="https://github.com/0al-spec/SpecGraph"><img src="assets/specgraph.svg" width="21%" alt="SpecGraph"></a><a
    href="https://github.com/0al-spec/SpecPM"><img src="assets/specpm.svg" width="21%" alt="SpecPM"></a><a
    href="https://github.com/0al-spec/Hypercode"><img src="assets/hypercode.svg" width="21%" alt="Hypercode"></a>
</p>

## From intent to outcome

I’ve been building iOS apps since 2011. Today I work on **zero-trust agentic development**.

Suppose I ask a coding agent to revoke my access. It removes a permission. Its test passes.

**I’m still signed in on my phone. What happens when I pull to refresh?**

I want to see the server deny that next request. I’m building [**SpecGraph**](https://github.com/0al-spec/SpecGraph) to trace the path from the words “revoke access” to the code, the test and the response my phone actually gets.

**[Try SpecGraph →](https://github.com/0al-spec/SpecGraph#try-specdraft)** Draft the access rule and preview it locally. No model or API key required.

### Inside [0AL — Zero-trust Agents Layer](https://github.com/0al-spec)

For every task I delegate, I want to define what the agent may change and how someone else can verify the outcome.

- **Intent** · [Ontology](https://github.com/0al-spec/Ontology) defines the terms. [SpecSpace](https://github.com/0al-spec/SpecSpace) visualizes the graph. [SpecPM](https://github.com/0al-spec/SpecPM) manages dependencies between specs.
- **Authority** · [Agent Passport](https://github.com/0al-spec/agent-passport) describes who an agent is and [what it may access](https://github.com/0al-spec/agent-passport/blob/main/examples/log-processor.passport.yaml).
- **Verification** · [Feature Passport](https://github.com/0al-spec/FeaturePassport) defines what evidence a feature needs. [SpecLink](https://github.com/0al-spec/SpecLink) ties it to Swift code, tests and [observed calls](https://github.com/0al-spec/SpecLink/tree/main/Examples/Dispatch).
- **Architecture** · I’m developing [Hypercode](https://github.com/0al-spec/Hypercode) so I can change a system’s deployment context while keeping its structure intact.

[How 0AL began (RU)](https://egormerkushev.ru/2025/08/15/0al-zero-trust-agents-layer/) · [Papers on Specification–Implementation Balance](https://github.com/0al-spec/Metrics)

### My most starred repositories

- [**XcodeMCPWrapper**](https://github.com/SoundBlaster/XcodeMCPWrapper) lets several MCP clients share one connection to Xcode.
- [**SwiftJev**](https://github.com/SoundBlaster/SwiftJev) brings typed decisions from TypeSafe’s Jev model to Swift.
- [**Flow**](https://github.com/SoundBlaster/Flow) guides coding agents from planning through review.
- [**FSD**](https://github.com/SoundBlaster/FSD) demonstrates Feature-Sliced Design in a SwiftUI app.
- [**SwiftUIBlur**](https://github.com/SoundBlaster/SwiftUIBlur) brings adjustable UIKit blur to SwiftUI.

<details>
<summary>More libraries and developer tools</summary>

- **Swift** · [SpecificationCore](https://github.com/SoundBlaster/SpecificationCore) · [SpecificationKit](https://github.com/SoundBlaster/SpecificationKit) · [SpecificationConfig](https://github.com/SoundBlaster/SpecificationConfig) · [ScreenKit](https://github.com/SoundBlaster/ScreenKit) · [Patchwork](https://github.com/SoundBlaster/Patchwork)
- **Tools** · [Hyperprompt](https://github.com/0al-spec/Hyperprompt) · [Screener](https://github.com/SoundBlaster/Screener) · [docc2context](https://github.com/SoundBlaster/docc2context) · [BuildHunter](https://github.com/SoundBlaster/BuildHunter) · [ISOInspector](https://github.com/SoundBlaster/ISOInspector)

</details>

### On the App Store

I’ve also built a tool for sorting a box of markers by color, a photo compressor, a racing game with a track editor and a little digital rain for Apple TV.

<p align="center">
  <a href="https://apps.apple.com/us/app/markermap-sort-by-color/id6849642815"><img src="assets/markermap.svg" width="24%" alt="MarkerMap"></a><a
    href="https://apps.apple.com/us/app/7-of-10/id6819879067"><img src="assets/7of10.svg" width="24%" alt="7 of 10"></a><a
    href="https://apps.apple.com/us/app/voxel-race/id6835211727"><img src="assets/voxelrace.svg" width="24%" alt="Voxel Race"></a><a
    href="https://apps.apple.com/us/app/dreams-tv/id6826786729"><img src="assets/dreams-tv.svg" width="24%" alt="Dreams TV"></a>
</p>

[All my apps](https://apps.apple.com/us/developer/egor-merkushev/id736197153) · [Blog](https://egormerkushev.ru/) · [LinkedIn](https://www.linkedin.com/in/egormerkushev) · [X](https://x.com/egormerkushev) · [VK](https://vk.com/objc)
