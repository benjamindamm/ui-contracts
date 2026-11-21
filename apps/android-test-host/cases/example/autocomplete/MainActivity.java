package org.uicontracts.testhost;

import android.app.Activity;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.util.List;
import java.util.Locale;

public final class MainActivity extends Activity {
    private record City(String key, String label, boolean disabled) {}
    private static final List<City> CITIES = List.of(
        new City("basel", "Basel", false),
        new City("bern", "Bern", false),
        new City("zurich", "Zürich", false),
        new City("zug", "Zug", true)
    );

    private final Handler handler = new Handler(Looper.getMainLooper());
    private EditText query;
    private LinearLayout results;
    private ScrollView popup;
    private TextView status;
    private TextView committed;
    private Button cancel;
    private Typeface inter;
    private int sequence;
    private boolean writingSelection;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        inter = Typeface.createFromAsset(getAssets(), "Inter-Regular.ttf");
        LinearLayout screen = new LinearLayout(this);
        screen.setOrientation(LinearLayout.VERTICAL);
        screen.setPadding(dp(24), dp(24), dp(24), dp(24));
        screen.setBackgroundColor(Color.WHITE);
        screen.setFocusableInTouchMode(true);
        setContentView(screen);
        LinearLayout component = new LinearLayout(this);
        component.setOrientation(LinearLayout.VERTICAL);
        int width = Math.min(dp(320), getResources().getDisplayMetrics().widthPixels - dp(48));
        screen.addView(component, new LinearLayout.LayoutParams(width, -2));

        TextView label = new TextView(this);
        label.setText("Stadt auswählen");
        label.setTextColor(Color.rgb(23, 43, 77));
        label.setTextSize(14);
        label.setTypeface(inter);
        component.addView(label, new LinearLayout.LayoutParams(-1, dp(20)));
        query = new EditText(this);
        query.setId(View.generateViewId());
        label.setLabelFor(query.getId());
        query.setHint("Stadt suchen …");
        query.setSingleLine();
        query.setTextSize(14);
        query.setTypeface(inter);
        query.setTextColor(Color.rgb(23, 43, 77));
        query.setHintTextColor(Color.rgb(100, 116, 139));
        query.setMinHeight(dp(44));
        query.setPadding(dp(12), 0, dp(12), 0);
        GradientDrawable field = new GradientDrawable();
        field.setColor(Color.WHITE);
        field.setCornerRadius(dp(8));
        field.setStroke(dp(1), Color.rgb(203, 213, 225));
        query.setBackground(field);
        component.addView(query, new LinearLayout.LayoutParams(-1, dp(44)));
        LinearLayout.LayoutParams fieldLayout = (LinearLayout.LayoutParams) query.getLayoutParams();
        fieldLayout.topMargin = dp(8);

        results = new LinearLayout(this);
        results.setOrientation(LinearLayout.VERTICAL);
        popup = new ScrollView(this);
        popup.addView(results);
        popup.setVisibility(View.GONE);
        GradientDrawable surface = new GradientDrawable();
        surface.setColor(Color.WHITE);
        surface.setCornerRadius(dp(8));
        popup.setBackground(surface);
        popup.setClipToOutline(true);
        popup.setElevation(dp(4));
        LinearLayout.LayoutParams popupLayout = new LinearLayout.LayoutParams(-1, 0);
        popupLayout.topMargin = dp(8);
        component.addView(popup, popupLayout);
        status = new TextView(this);
        status.setTextSize(12);
        status.setTypeface(inter);
        status.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);
        LinearLayout.LayoutParams statusLayout = new LinearLayout.LayoutParams(-1, dp(20));
        statusLayout.topMargin = dp(8);
        component.addView(status, statusLayout);
        cancel = new Button(this);
        cancel.setText("Suche schliessen");
        cancel.setAllCaps(false);
        cancel.setVisibility(View.GONE);
        cancel.setOnClickListener(view -> close(""));
        screen.addView(cancel);
        committed = new TextView(this);
        committed.setText("Bestätigter Schlüssel: —");
        screen.addView(committed);

        query.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence s, int start, int count, int after) {}
            @Override public void onTextChanged(CharSequence s, int start, int before, int count) {
                if (!writingSelection) search(s.toString());
            }
            @Override public void afterTextChanged(Editable value) {}
        });
        screen.requestFocus();
    }

    private void search(String text) {
        int request = ++sequence;
        results.removeAllViews();
        popup.setVisibility(View.GONE);
        cancel.setVisibility(View.VISIBLE);
        ((GradientDrawable) query.getBackground()).setStroke(dp(1), Color.rgb(37, 99, 235));
        status.setTextColor(Color.rgb(100, 116, 139));
        status.setText("Städte werden geladen.");
        handler.postDelayed(() -> {
            if (request != sequence) {
                android.util.Log.i("UIContracts", "stale:" + text);
                return;
            }
            if (text.equals("!")) {
                status.setTextColor(Color.rgb(185, 28, 28));
                status.setText("Städte konnten nicht geladen werden.");
                return;
            }
            String needle = text.toLowerCase(Locale.ROOT);
            int count = 0;
            for (City city : CITIES) {
                if (!city.label().toLowerCase(Locale.ROOT).contains(needle)) continue;
                count++;
                Button option = new Button(this);
                option.setText(city.label());
                option.setAllCaps(false);
                option.setGravity(Gravity.CENTER_VERTICAL | Gravity.START);
                option.setTypeface(inter);
                option.setTextSize(14);
                option.setPadding(dp(12), 0, dp(12), 0);
                option.setBackgroundColor(Color.WHITE);
                option.setTextColor(city.disabled() ? Color.rgb(148, 163, 184) : Color.rgb(23, 43, 77));
                option.setEnabled(!city.disabled());
                option.setOnClickListener(view -> commit(city));
                results.addView(option, new LinearLayout.LayoutParams(-1, dp(32)));
            }
            LinearLayout.LayoutParams viewport = (LinearLayout.LayoutParams) popup.getLayoutParams();
            viewport.height = dp(Math.min(160, count * 32));
            popup.setLayoutParams(viewport);
            popup.setVisibility(count > 0 ? View.VISIBLE : View.GONE);
            status.setText(count > 0 ? count + " Städte verfügbar." : "Keine Städte gefunden.");
        }, text.equalsIgnoreCase("b") ? 1800 : 300);
    }

    private void commit(City city) {
        if (city.disabled()) return;
        writingSelection = true;
        query.setText(city.label());
        query.setSelection(query.length());
        writingSelection = false;
        committed.setText("Bestätigter Schlüssel: " + city.key());
        android.util.Log.i("UIContracts", "value-change:" + city.key());
        close("Ausgewählt: " + city.label() + ".");
    }

    private void close(String message) {
        sequence++;
        popup.setVisibility(View.GONE);
        results.removeAllViews();
        cancel.setVisibility(View.GONE);
        ((GradientDrawable) query.getBackground()).setStroke(dp(1), Color.rgb(203, 213, 225));
        status.setText(message);
    }

    private int dp(int amount) {
        return Math.round(amount * getResources().getDisplayMetrics().density);
    }
}
