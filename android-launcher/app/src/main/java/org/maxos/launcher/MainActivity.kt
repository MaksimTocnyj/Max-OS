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
    private lateinit var widgetBoard: LinearLayout
    private val widgetPrefs by lazy { getSharedPreferences("max_home_widgets", MODE_PRIVATE) }
    private val widgetOptions = arrayOf("Часы", "Дата", "Батарея", "Заметки", "Быстрые действия")
    private var apps: List<android.content.pm.ResolveInfo> = emptyList()

    private val tick = object : Runnable {
        override fun run() {
            if (::clock.isInitialized) {
                clock.text = SimpleDateFormat("HH:mm", Locale.getDefault()).format(Date())
                date.text = SimpleDateFormat("EEEE, d MMMM", Locale.getDefault()).format(Date())
            }
            handler.postDelayed(this, 1000L)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(17, 24, 42)
        window.navigationBarColor = Color.rgb(17, 24, 42)
        window.decorView.systemUiVisibility = 0
        buildHome()
        loadApps()
        handler.post(tick)
    }

    override fun onResume() {
        super.onResume()
        if (::appGrid.isInitialized) loadApps()
    }

    override fun onDestroy() {
        handler.removeCallbacks(tick)
        super.onDestroy()
    }

    private fun buildHome() {
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(22), dp(28), dp(22), dp(16))
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.rgb(13, 20, 39), Color.rgb(35, 48, 76), Color.rgb(18, 30, 52))
            )
        }

        val brand = TextView(this).apply {
            text = "MAX OS"
            textSize = 14f
            letterSpacing = 0.28f
            setTextColor(Color.rgb(194, 214, 255))
            typeface = Typeface.create("sans-serif-medium", Typeface.NORMAL)
        }
        root.addView(brand, matchWrap())

        clock = TextView(this).apply {
            text = "--:--"
            textSize = 58f
            setTextColor(Color.WHITE)
            typeface = Typeface.create("sans-serif-light", Typeface.NORMAL)
            setPadding(0, dp(30), 0, 0)
        }
        root.addView(clock, matchWrap())

        date = TextView(this).apply {
            textSize = 15f
            setTextColor(Color.rgb(205, 215, 235))
            setPadding(0, 0, 0, dp(22))
        }
        root.addView(date, matchWrap())

        val widgetHeader = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
        }
        val widgetTitle = TextView(this).apply {
            text = "МОИ ВИДЖЕТЫ"
            textSize = 11f
            letterSpacing = 0.16f
            setTextColor(Color.rgb(184, 201, 231))
        }
        widgetHeader.addView(widgetTitle, LinearLayout.LayoutParams(0, dp(42), 1f))
        val addWidget = TextView(this).apply {
            text = "+ Добавить"
            textSize = 12f
            setTextColor(Color.rgb(220, 231, 255))
            setPadding(dp(12), dp(8), dp(12), dp(8))
            background = GradientDrawable().apply {
                cornerRadius = dp(18).toFloat()
                setColor(Color.argb(48, 255, 255, 255))
                setStroke(dp(1), Color.argb(60, 255, 255, 255))
            }
            setOnClickListener { configureWidgets() }
        }
        widgetHeader.addView(addWidget)
        root.addView(widgetHeader, matchWrap())
        widgetBoard = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(0, dp(4), 0, dp(8))
        }
        root.addView(widgetBoard, matchWrap())
        renderWidgets()

        val glass = GradientDrawable().apply {
            setColor(Color.argb(42, 255, 255, 255))
            cornerRadius = dp(24).toFloat()
            setStroke(dp(1), Color.argb(48, 255, 255, 255))
        }
        search = EditText(this).apply {
            hint = "Поиск приложений"
            setHintTextColor(Color.rgb(190, 199, 218))
            setTextColor(Color.WHITE)
            textSize = 16f
            setSingleLine(true)
            imeOptions = EditorInfo.IME_ACTION_SEARCH
            background = glass
            setPadding(dp(18), dp(13), dp(18), dp(13))
            setOnEditorActionListener { _, _, _ -> renderApps(); true }
            addTextChangedListener(SimpleTextWatcher { renderApps() })
        }
        root.addView(search, LinearLayout.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT, dp(52)
        ))

        val section = TextView(this).apply {
            text = "ПРИЛОЖЕНИЯ"
            textSize = 11f
            letterSpacing = 0.18f
            setTextColor(Color.rgb(184, 201, 231))
            setPadding(dp(3), dp(22), 0, dp(10))
        }
        val defender = android.widget.Button(this).apply {
            text = "MAX Defender"
            setOnClickListener { startActivity(Intent(this@MainActivity, DefenderActivity::class.java)) }
        }
        root.addView(defender, matchWrap())
        root.addView(section, matchWrap())

        val scroll = ScrollView(this).apply {
            isFillViewport = false
            overScrollMode = View.OVER_SCROLL_NEVER
        }
        appGrid = GridLayout(this).apply {
            columnCount = 3
            useDefaultMargins = false
            alignmentMode = GridLayout.ALIGN_BOUNDS
        }
        scroll.addView(appGrid, ViewGroup.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
        ))
        root.addView(scroll, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f))

        val bottom = TextView(this).apply {
            text = "MAX OS  •  Preview 0.3.2"
            textSize = 11f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(151, 169, 203))
            setPadding(0, dp(14), 0, 0)
        }
        root.addView(bottom, matchWrap())
        setContentView(root)
    }

    private fun loadApps() {
        val intent = Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER)
        apps = packageManager.queryIntentActivities(intent, 0)
            .filter { it.activityInfo.packageName != packageName }
            .sortedBy { it.loadLabel(packageManager).toString().lowercase(Locale.getDefault()) }
        renderApps()
    }

    private fun renderApps() {
        if (!::appGrid.isInitialized) return
        val query = if (::search.isInitialized) search.text.toString().trim()
            .lowercase(Locale.getDefault()) else ""
        val filtered = apps.filter {
            it.loadLabel(packageManager).toString().lowercase(Locale.getDefault()).contains(query)
        }
        appGrid.removeAllViews()
        val builtInCount = addBuiltInApps(query)
        val cellWidth = ((resources.displayMetrics.widthPixels / resources.displayMetrics.density).toInt() - 44) / 3
        filtered.forEach { info ->
            val tile = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                gravity = Gravity.CENTER
                setPadding(dp(4), dp(10), dp(4), dp(12))
                isClickable = true
                isFocusable = true
                setOnClickListener {
                    val launch = packageManager.getLaunchIntentForPackage(info.activityInfo.packageName)
                    if (launch != null) {
                        try { startActivity(launch) }
                        catch (_: Exception) {
                            Toast.makeText(this@MainActivity, "Не удалось открыть приложение", Toast.LENGTH_SHORT).show()
                        }
                    }
                }
            }
            val icon = TextView(this).apply {
                text = " "
                gravity = Gravity.CENTER
                background = GradientDrawable().apply {
                    shape = GradientDrawable.RECTANGLE
                    cornerRadius = dp(19).toFloat()
                    setColor(Color.argb(45, 255, 255, 255))
                    setStroke(dp(1), Color.argb(55, 255, 255, 255))
                }
                val drawable = info.loadIcon(packageManager)
                drawable.setBounds(0, 0, dp(34), dp(34))
                setCompoundDrawables(null, drawable, null, null)
            }
            icon.contentDescription = info.loadLabel(packageManager)
            tile.addView(icon, LinearLayout.LayoutParams(dp(68), dp(68)))
            val label = TextView(this).apply {
                text = info.loadLabel(packageManager)
                textSize = 11f
                gravity = Gravity.CENTER
                maxLines = 2
                ellipsize = android.text.TextUtils.TruncateAt.END
                setTextColor(Color.WHITE)
                setPadding(0, dp(6), 0, 0)
            }
            tile.addView(label, LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
            ))
            appGrid.addView(tile, GridLayout.LayoutParams().apply {
                width = cellWidth
                height = ViewGroup.LayoutParams.WRAP_CONTENT
                columnSpec = GridLayout.spec(GridLayout.UNDEFINED, 1f)
                setMargins(0, 0, 0, dp(4))
            })
        }
        if (filtered.isEmpty() && builtInCount == 0) {
            val empty = TextView(this).apply {
                text = "Ничего не найдено"
                setTextColor(Color.LTGRAY)
                setPadding(dp(8), dp(12), 0, 0)
            }
            appGrid.addView(empty)
        }
    }


    private fun addBuiltInApps(query: String): Int {
        val cellWidth = ((resources.displayMetrics.widthPixels / resources.displayMetrics.density).toInt() - 44) / 3
        val builtIns = listOf(
            Triple("MAX Проводник", "📁", { openFilePicker() }),
            Triple("Настройки", "⚙️", { startSystemIntent(Intent(android.provider.Settings.ACTION_SETTINGS)) }),
            Triple("MAX Market", "🛍️", { showMaxPage("MAX Market", "Магазин приложений MAX. Каталог и установка приложений будут подключены в следующих версиях.") }),
            Triple("MaxGram", "✉️", { showMaxPage("MaxGram", "Отдельный мессенджер экосистемы MAX. Здесь появится вход через MAX ID и список чатов.") }),
            Triple("MAX AI", "✦", { showMaxPage("MAX AI", "ИИ-помощник MAX. Подключение к MAX AI API будет добавлено в следующем этапе.") }),
            Triple("Телефон", "☎️", { startActivity(Intent(this, MaxPhoneActivity::class.java)) }),
            Triple("Контакты", "👤", { startSystemIntent(Intent(Intent.ACTION_VIEW, android.net.Uri.parse("content://contacts/people/"))) }),
            Triple("Сообщения", "💬", { startSystemIntent(Intent(Intent.ACTION_SENDTO, android.net.Uri.parse("smsto:"))) }),
            Triple("Браузер", "🌐", { startSystemIntent(Intent(Intent.ACTION_VIEW, android.net.Uri.parse("https://example.com"))) })
        )
        val visible = builtIns.filter { it.first.lowercase(Locale.getDefault()).contains(query) }
        visible.forEach { item ->
            val tile = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                gravity = Gravity.CENTER
                setPadding(dp(4), dp(10), dp(4), dp(12))
                isClickable = true
                isFocusable = true
                setOnClickListener { item.third.invoke() }
            }
            val icon = TextView(this).apply {
                text = item.second
                textSize = 27f
                gravity = Gravity.CENTER
                background = GradientDrawable().apply {
                    cornerRadius = dp(19).toFloat()
                    setColor(Color.argb(48, 255, 255, 255))
                    setStroke(dp(1), Color.argb(60, 255, 255, 255))
                }
            }
            tile.addView(icon, LinearLayout.LayoutParams(dp(62), dp(62)))
            val label = TextView(this).apply {
                text = item.first
                textSize = 11f
                gravity = Gravity.CENTER
                maxLines = 2
                setTextColor(Color.WHITE)
                setPadding(0, dp(6), 0, 0)
            }
            tile.addView(label, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT))
            appGrid.addView(tile, GridLayout.LayoutParams().apply {
                width = cellWidth
                height = ViewGroup.LayoutParams.WRAP_CONTENT
                columnSpec = GridLayout.spec(GridLayout.UNDEFINED, 1f)
                setMargins(0, 0, 0, dp(4))
            })
        }
        return visible.size
    }


    private fun configureWidgets() {
        val selected = widgetPrefs.getStringSet("selected", setOf("Часы", "Батарея", "Быстрые действия"))?.toMutableSet() ?: mutableSetOf()
        android.app.AlertDialog.Builder(this)
            .setTitle("Виджеты рабочего стола")
            .setMultiChoiceItems(widgetOptions, widgetOptions.map { selected.contains(it) }.toBooleanArray()) { _, which, checked ->
                if (checked) selected.add(widgetOptions[which]) else selected.remove(widgetOptions[which])
            }
            .setPositiveButton("Применить") { _, _ ->
                widgetPrefs.edit().putStringSet("selected", selected.toSet()).apply()
                renderWidgets()
            }
            .setNegativeButton("Отмена", null)
            .show()
    }

    private fun renderWidgets() {
        if (!::widgetBoard.isInitialized) return
        widgetBoard.removeAllViews()
        val selected = widgetPrefs.getStringSet("selected", setOf("Часы", "Батарея", "Быстрые действия")) ?: emptySet()
        widgetOptions.filter { selected.contains(it) }.forEach { name ->
            val card = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                setPadding(dp(15), dp(11), dp(15), dp(11))
                background = GradientDrawable().apply {
                    cornerRadius = dp(18).toFloat()
                    setColor(Color.argb(38, 255, 255, 255))
                    setStroke(dp(1), Color.argb(50, 255, 255, 255))
                }
            }
            val heading = TextView(this).apply {
                text = name.uppercase(Locale.getDefault())
                textSize = 10f
                letterSpacing = 0.12f
                setTextColor(Color.rgb(180, 199, 230))
            }
            card.addView(heading)
            val value = TextView(this).apply {
                textSize = 18f
                setTextColor(Color.WHITE)
                setPadding(0, dp(4), 0, 0)
            }
            when (name) {
                "Часы" -> value.text = SimpleDateFormat("HH:mm", Locale.getDefault()).format(Date())
                "Дата" -> value.text = SimpleDateFormat("EEEE, d MMMM", Locale.getDefault()).format(Date())
                "Батарея" -> {
                    val battery = registerReceiver(null, android.content.IntentFilter(Intent.ACTION_BATTERY_CHANGED))
                    val level = battery?.getIntExtra(android.os.BatteryManager.EXTRA_LEVEL, -1) ?: -1
                    val scale = battery?.getIntExtra(android.os.BatteryManager.EXTRA_SCALE, 100) ?: 100
                    value.text = if (level >= 0 && scale > 0) "Заряд: ${level * 100 / scale}%" else "Состояние батареи недоступно"
                }
                "Заметки" -> {
                    value.text = widgetPrefs.getString("note", "Нажми, чтобы добавить заметку") ?: ""
                    card.setOnClickListener {
                        val input = EditText(this).apply {
                            setText(widgetPrefs.getString("note", ""))
                            hint = "Твоя заметка"
                        }
                        android.app.AlertDialog.Builder(this@MainActivity)
                            .setTitle("Заметки MAX")
                            .setView(input)
                            .setPositiveButton("Сохранить") { _, _ ->
                                widgetPrefs.edit().putString("note", input.text.toString()).apply()
                                renderWidgets()
                            }
                            .setNegativeButton("Отмена", null)
                            .show()
                    }
                }
                "Быстрые действия" -> {
                    value.text = "Настройки     Телефон     Defender"
                    card.setOnClickListener {
                        val actions = arrayOf("Настройки", "Телефон", "MAX Defender")
                        android.app.AlertDialog.Builder(this@MainActivity)
                            .setTitle("Быстрые действия")
                            .setItems(actions) { _, which ->
                                when (which) {
                                    0 -> startSystemIntent(Intent(android.provider.Settings.ACTION_SETTINGS))
                                    1 -> startActivity(Intent(this@MainActivity, MaxPhoneActivity::class.java))
                                    2 -> startActivity(Intent(this@MainActivity, DefenderActivity::class.java))
                                }
                            }.show()
                    }
                }
            }
            card.addView(value)
            widgetBoard.addView(card, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = dp(7)
            })
        }
    }

    private fun startSystemIntent(intent: Intent) {
        try {
            startActivity(intent)
        } catch (_: Exception) {
            Toast.makeText(this, "Подходящее системное приложение не найдено", Toast.LENGTH_SHORT).show()
        }
    }

    private fun openFilePicker() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            type = "*/*"
            addCategory(Intent.CATEGORY_OPENABLE)
        }
        startSystemIntent(intent)
    }

    private fun showMaxPage(title: String, message: String) {
        android.app.AlertDialog.Builder(this)
            .setTitle(title)
            .setMessage(message)
            .setPositiveButton("Понятно", null)
            .show()
    }

    private fun dp(value: Int): Int = (value * resources.displayMetrics.density).toInt()

    private fun matchWrap() = LinearLayout.LayoutParams(
        ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
    )
}

private class SimpleTextWatcher(private val changed: () -> Unit) :
    android.text.TextWatcher {
    override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) = Unit
    override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) = changed()
    override fun afterTextChanged(s: android.text.Editable?) = Unit
}
