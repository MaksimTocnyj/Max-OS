package org.maxos.launcher

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.view.inputmethod.EditorInfo
import android.widget.EditText
import android.widget.GridLayout
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class MainActivity : Activity() {
    private val handler = Handler(Looper.getMainLooper())
    private lateinit var clock: TextView
    private lateinit var date: TextView
    private lateinit var search: EditText
    private lateinit var appGrid: GridLayout
    private var apps: List<android.content.pm.ResolveInfo> = emptyList()
    private val ink = Color.rgb(28, 32, 48)
    private val muted = Color.rgb(116, 123, 143)
    private val canvas = Color.rgb(245, 246, 251)

    private val tick = object : Runnable {
        override fun run() {
            if (::clock.isInitialized) {
                val now = Date()
                clock.text = SimpleDateFormat("HH:mm", Locale.getDefault()).format(now)
                date.text = SimpleDateFormat("EEEE, d MMMM", Locale.getDefault()).format(now)
            }
            handler.postDelayed(this, 1000L)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = canvas
        window.navigationBarColor = canvas
        window.decorView.systemUiVisibility = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR or View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
        buildHome()
        loadApps()
        handler.post(tick)
    }
    override fun onResume() { super.onResume(); if (::appGrid.isInitialized) loadApps() }
    override fun onDestroy() { handler.removeCallbacks(tick); super.onDestroy() }

    private fun buildHome() {
        val page = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setBackgroundColor(canvas) }
        val scroll = ScrollView(this).apply { overScrollMode = View.OVER_SCROLL_NEVER; clipToPadding = false }
        val content = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(22), dp(18), dp(22), dp(14)) }
        val top = LinearLayout(this).apply { gravity = Gravity.CENTER_VERTICAL }
        top.addView(TextView(this).apply {
            text = "✦  MAX OS"; textSize = 14f; letterSpacing = .08f
            typeface = Typeface.create("sans-serif-medium", 0); setTextColor(Color.rgb(85, 91, 220))
        }, LinearLayout.LayoutParams(0, dp(38), 1f))
        top.addView(TextView(this).apply {
            text = "M"; textSize = 16f; gravity = Gravity.CENTER; setTextColor(Color.WHITE)
            background = shape(Color.rgb(100, 111, 230), 50)
        }, LinearLayout.LayoutParams(dp(38), dp(38)))
        content.addView(top)
        content.addView(TextView(this).apply {
            text = "ТВОЁ ПРОСТРАНСТВО"; textSize = 10f; letterSpacing = .18f
            setTextColor(muted); setPadding(0, dp(28), 0, dp(5))
        })
        clock = TextView(this).apply {
            text = "--:--"; textSize = 64f; letterSpacing = -.05f
            typeface = Typeface.create("sans-serif-light", 0); setTextColor(ink)
        }
        content.addView(clock)
        date = TextView(this).apply { textSize = 15f; setTextColor(muted); setPadding(0, 0, 0, dp(20)) }
        content.addView(date)

        val hero = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL; setPadding(dp(19), dp(17), dp(19), dp(17))
            background = shape(Color.rgb(83, 91, 218), 25)
            isClickable = true; setOnClickListener { open(MaxAIActivity::class.java) }
        }
        hero.addView(TextView(this).apply { text = "GENE  /  PERSONAL SYSTEM"; textSize = 10f; letterSpacing = .13f; setTextColor(Color.rgb(220, 223, 255)) })
        hero.addView(TextView(this).apply {
            text = "Технологии, которые\nподстраиваются под тебя."; textSize = 21f
            typeface = Typeface.create("sans-serif-medium", 0); setTextColor(Color.WHITE); setPadding(0, dp(9), 0, dp(8))
        })
        hero.addView(TextView(this).apply { text = "Открыть MAX AI  →"; textSize = 13f; setTextColor(Color.WHITE) })
        content.addView(hero, match().apply { bottomMargin = dp(20) })

        content.addView(sectionTitle("БЫСТРЫЙ ДОСТУП", "Твои приложения"))
        val quick = GridLayout(this).apply { columnCount = 2; useDefaultMargins = false }
        quickCard(quick, "Заметки", "Личные записи", "✎", Color.rgb(255, 239, 218)) { open(MaxNotesActivity::class.java) }
        quickCard(quick, "MaxGram", "Сообщения", "◉", Color.rgb(225, 232, 255)) { open(MaxGramActivity::class.java) }
        quickCard(quick, "MAX Market", "Каталог приложений", "▦", Color.rgb(224, 244, 236)) { open(MaxMarketActivity::class.java) }
        quickCard(quick, "Defender", "Безопасность", "◇", Color.rgb(250, 229, 235)) { open(DefenderActivity::class.java) }
        content.addView(quick)

        val appsHeader = sectionTitle("ПРИЛОЖЕНИЯ", "Все инструменты MAX")
        appsHeader.setPadding(0, dp(23), 0, dp(10)); content.addView(appsHeader)
        search = EditText(this).apply {
            hint = "⌕   Поиск приложений"; textSize = 14f; setTextColor(ink); setHintTextColor(muted)
            setSingleLine(true); imeOptions = EditorInfo.IME_ACTION_SEARCH
            background = shape(Color.WHITE, 18); setPadding(dp(16), 0, dp(16), 0)
            addTextChangedListener(SimpleTextWatcher { renderApps() })
        }
        content.addView(search, LinearLayout.LayoutParams(-1, dp(48)).apply { bottomMargin = dp(12) })
        appGrid = GridLayout(this).apply { columnCount = 4; useDefaultMargins = false }
        content.addView(appGrid)
        scroll.addView(content); page.addView(scroll, LinearLayout.LayoutParams(-1, 0, 1f))

        val dock = LinearLayout(this).apply { gravity = Gravity.CENTER; setPadding(dp(12), dp(9), dp(12), dp(12)); background = shape(Color.WHITE, 24) }
        dockItem(dock, "⌂", "Домой") {}
        dockItem(dock, "✦", "AI") { open(MaxAIActivity::class.java) }
        dockItem(dock, "▦", "Market") { open(MaxMarketActivity::class.java) }
        dockItem(dock, "⚙", "Система") { system(Intent(android.provider.Settings.ACTION_SETTINGS)) }
        page.addView(dock, LinearLayout.LayoutParams(-1, -2).apply { setMargins(dp(15), dp(5), dp(15), dp(8)) })
        setContentView(page)
    }

    private fun sectionTitle(title: String, subtitle: String) = LinearLayout(this).apply {
        orientation = LinearLayout.VERTICAL
        addView(TextView(this@MainActivity).apply { text = title; textSize = 10f; letterSpacing = .15f; setTextColor(muted) })
        addView(TextView(this@MainActivity).apply {
            text = subtitle; textSize = 16f; setTextColor(ink)
            typeface = Typeface.create("sans-serif-medium", 0); setPadding(0, dp(4), 0, dp(10))
        })
    }

    private fun quickCard(grid: GridLayout, title: String, sub: String, glyph: String, tint: Int, action: () -> Unit) {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL; setPadding(dp(14), dp(13), dp(12), dp(13))
            background = shape(Color.WHITE, 20); isClickable = true; setOnClickListener { action() }
        }
        card.addView(TextView(this).apply {
            text = glyph; textSize = 20f; gravity = Gravity.CENTER; setTextColor(ink); background = shape(tint, 14)
        }, LinearLayout.LayoutParams(dp(42), dp(42)))
        card.addView(TextView(this).apply { text = title; textSize = 14f; setTextColor(ink); typeface = Typeface.create("sans-serif-medium", 0); setPadding(0, dp(10), 0, dp(2)) })
        card.addView(TextView(this).apply { text = sub; textSize = 11f; setTextColor(muted) })
        grid.addView(card, GridLayout.LayoutParams().apply {
            width = 0; height = -2; columnSpec = GridLayout.spec(GridLayout.UNDEFINED, 1f)
            setMargins(dp(3), dp(3), dp(5), dp(5))
        })
    }

    private fun loadApps() {
        val intent = Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER)
        apps = packageManager.queryIntentActivities(intent, 0).filter { it.activityInfo.packageName != packageName }
            .sortedBy { it.loadLabel(packageManager).toString().lowercase(Locale.getDefault()) }
        renderApps()
    }
    private fun renderApps() {
        if (!::appGrid.isInitialized) return
        val q = if (::search.isInitialized) search.text.toString().trim().lowercase(Locale.getDefault()) else ""
        appGrid.removeAllViews()
        val builtIns = listOf(
            Triple("Проводник", "▤", { filePicker() }), Triple("Настройки", "⚙", { system(Intent(android.provider.Settings.ACTION_SETTINGS)) }),
            Triple("Market", "▦", { open(MaxMarketActivity::class.java) }), Triple("MaxGram", "◉", { open(MaxGramActivity::class.java) }),
            Triple("MAX AI", "✦", { open(MaxAIActivity::class.java) }), Triple("Заметки", "✎", { open(MaxNotesActivity::class.java) }),
            Triple("Телефон", "☎", { open(MaxPhoneActivity::class.java) }), Triple("Defender", "◇", { open(DefenderActivity::class.java) }),
            Triple("Терминал", ">_", { open(MaxTerminalActivity::class.java) })
        )
        builtIns.filter { it.first.lowercase(Locale.getDefault()).contains(q) }.forEach { (name, glyph, action) ->
            appTile(name, glyph, tint(name), action)
        }
        apps.filter { it.loadLabel(packageManager).toString().lowercase(Locale.getDefault()).contains(q) }.forEach { info ->
            val tile = appTile(info.loadLabel(packageManager).toString(), " ", Color.WHITE) {
                packageManager.getLaunchIntentForPackage(info.activityInfo.packageName)?.let { launch ->
                    try { startActivity(launch) } catch (_: Exception) { Toast.makeText(this, "Не удалось открыть приложение", Toast.LENGTH_SHORT).show() }
                }
            }
            val icon = tile.getChildAt(0) as TextView
            val drawable = info.loadIcon(packageManager); drawable.setBounds(0, 0, dp(30), dp(30))
            icon.text = ""; icon.setCompoundDrawables(null, drawable, null, null)
        }
        if (appGrid.childCount == 0) appGrid.addView(TextView(this).apply { text = "Ничего не найдено"; setTextColor(muted) })
    }

    private fun appTile(name: String, glyph: String, tint: Int, action: () -> Unit): LinearLayout {
        val tile = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER; setPadding(dp(2), dp(7), dp(2), dp(9)); isClickable = true; setOnClickListener { action() } }
        tile.addView(TextView(this).apply { text = glyph; textSize = 25f; gravity = Gravity.CENTER; setTextColor(if (tint == Color.WHITE) ink else Color.WHITE); background = shape(tint, 17) }, LinearLayout.LayoutParams(dp(58), dp(58)))
        tile.addView(TextView(this).apply { text = name; textSize = 10f; gravity = Gravity.CENTER; maxLines = 2; setTextColor(ink); setPadding(0, dp(5), 0, 0) }, LinearLayout.LayoutParams(-1, -2))
        appGrid.addView(tile, GridLayout.LayoutParams().apply { width = 0; height = -2; columnSpec = GridLayout.spec(GridLayout.UNDEFINED, 1f) })
        return tile
    }
    private fun dockItem(dock: LinearLayout, glyph: String, name: String, action: () -> Unit) {
        dock.addView(LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER; setPadding(dp(8), dp(3), dp(8), dp(3)); setOnClickListener { action() }
            addView(TextView(this@MainActivity).apply { text = glyph; textSize = 21f; gravity = Gravity.CENTER; setTextColor(Color.rgb(91, 99, 218)) })
            addView(TextView(this@MainActivity).apply { text = name; textSize = 9f; setTextColor(muted) })
        }, LinearLayout.LayoutParams(0, -2, 1f))
    }
    private fun tint(name: String) = when(name) {
        "MAX AI" -> Color.rgb(103,111,231); "MaxGram" -> Color.rgb(65,155,222); "Market" -> Color.rgb(67,173,132)
        "Заметки" -> Color.rgb(232,166,72); "Телефон" -> Color.rgb(67,178,126); "Defender" -> Color.rgb(222,103,130)
        else -> Color.rgb(116,127,158)
    }
    private fun open(c: Class<out Activity>) { startActivity(Intent(this, c)) }
    private fun filePicker() = system(Intent(Intent.ACTION_OPEN_DOCUMENT).apply { type = "*/*"; addCategory(Intent.CATEGORY_OPENABLE) })
    private fun system(i: Intent) { try { startActivity(i) } catch (_: Exception) { Toast.makeText(this, "Приложение не найдено", Toast.LENGTH_SHORT).show() } }
    private fun shape(color: Int, radius: Int) = GradientDrawable().apply { setColor(color); cornerRadius = dp(radius).toFloat() }
    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()
    private fun match() = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
}
private class SimpleTextWatcher(private val changed: () -> Unit) : android.text.TextWatcher {
    override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) = Unit
    override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) = changed()
    override fun afterTextChanged(s: android.text.Editable?) = Unit
}
