import SwiftUI

private struct City: Identifiable {
    let id: String
    let label: String
    var disabled = false
}

private struct SearchScreen: View {
    private let cities = [
        City(id: "basel", label: "Basel"),
        City(id: "bern", label: "Bern"),
        City(id: "zurich", label: "Zürich"),
        City(id: "zug", label: "Zug", disabled: true)
    ]

    @State private var query = ""
    @State private var committedKey: String?
    @State private var results: [City] = []
    @State private var status = ""
    @State private var isOpen = false
    @State private var sequence = 0
    private let textColor = Color(red: 23.0 / 255, green: 43.0 / 255, blue: 77.0 / 255)
    private let muted = Color(red: 100.0 / 255, green: 116.0 / 255, blue: 139.0 / 255)
    private let border = Color(red: 203.0 / 255, green: 213.0 / 255, blue: 225.0 / 255)
    private let focus = Color(red: 37.0 / 255, green: 99.0 / 255, blue: 235.0 / 255)

    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text("Stadt auswählen")
                .font(.custom("Inter-Regular", size: 14))
                .frame(height: 20)
                .accessibilityHidden(true)
            TextField("Stadt suchen …", text: Binding(
                get: { query },
                set: { search($0) }
            ), prompt: Text("Stadt suchen …").foregroundStyle(muted))
            .accessibilityLabel("Stadt auswählen")
            .accessibilityIdentifier("query")
            .font(.custom("Inter-Regular", size: 14))
            .padding(.horizontal, 12)
            .frame(minHeight: 44)
            .overlay(RoundedRectangle(cornerRadius: 8).strokeBorder(isOpen ? focus : border))

            if !results.isEmpty {
                ScrollView {
                    VStack(alignment: .leading, spacing: 0) {
                        ForEach(results) { city in
                            Button { commit(city) } label: {
                                Text(city.label)
                                    .font(.custom("Inter-Regular", size: 14))
                                    .padding(.horizontal, 12)
                                    .frame(maxWidth: .infinity, minHeight: 32, alignment: .leading)
                                    .contentShape(Rectangle())
                            }
                                .buttonStyle(.plain)
                                .disabled(city.disabled)
                        }
                    }
                }
                .frame(height: min(160, CGFloat(results.count * 32)))
                .background(.white, in: RoundedRectangle(cornerRadius: 8))
                .clipShape(RoundedRectangle(cornerRadius: 8))
                .shadow(color: .black.opacity(0.2), radius: 4, y: 2)
            }
            if !status.isEmpty {
                Text(status)
                    .font(.custom("Inter-Regular", size: 12))
                    .frame(height: 20)
                    .foregroundStyle(status == "Städte konnten nicht geladen werden."
                        ? Color(red: 185.0 / 255, green: 28.0 / 255, blue: 28.0 / 255) : muted)
                    .accessibilityIdentifier("status")
            }
            if isOpen {
                Button("Suche schliessen") { close("") }
            }
            Text("Bestätigter Schlüssel: \(committedKey ?? "—")")
                .accessibilityIdentifier("committed")
            Spacer()
        }
        .foregroundStyle(textColor)
        .frame(maxWidth: 320, alignment: .leading)
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(24)
        .background(.white)
        .preferredColorScheme(.light)
        .onChange(of: status) { _, message in
            if !message.isEmpty {
                AccessibilityNotification.Announcement(message).post()
            }
        }
    }

    private func search(_ text: String) {
        query = text
        sequence += 1
        let request = sequence
        results = []
        isOpen = true
        status = "Städte werden geladen."

        Task { @MainActor in
            try? await Task.sleep(for: .milliseconds(text.lowercased() == "b" ? 1800 : 300))
            guard request == sequence else { return }
            if text == "!" {
                status = "Städte konnten nicht geladen werden."
                return
            }
            results = cities.filter { $0.label.lowercased().contains(text.lowercased()) }
            status = results.isEmpty ? "Keine Städte gefunden." : "\(results.count) Städte verfügbar."
        }
    }

    private func commit(_ city: City) {
        guard !city.disabled else { return }
        query = city.label
        committedKey = city.id
        print("value-change:\(city.id)")
        close("Ausgewählt: \(city.label).")
    }

    private func close(_ message: String) {
        sequence += 1
        results = []
        isOpen = false
        status = message
    }
}

@main
struct AutocompleteProofApp: App {
    var body: some Scene {
        WindowGroup { SearchScreen() }
    }
}
