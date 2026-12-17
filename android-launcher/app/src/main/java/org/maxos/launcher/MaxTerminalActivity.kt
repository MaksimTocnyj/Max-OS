package org.maxos.launcher

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.os.Bundle
import android.view.Gravity
import android.view.inputmethod.EditorInfo
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView

class MaxTerminalActivity : Activity() {
    private lateinit var output: TextView
    private lateinit var command: EditText
    private val green = Color.rgb(110, 255, 160)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(5, 12, 10)
        window.navigationBarColor = Color.rgb(5, 12, 10)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(18, 22, 18, 18)
            setBackgroundColor(Color.rgb(5, 12, 10))
        }
        val heading = TextView(this).apply {
            text = "MAX OS  •  SYSTEM CONSOLE"
            textSize = 17f
            setTextColor(green)
            typeface = Typeface.MONOSPACE
        }
        root.addView(heading)
        val scroll = ScrollView(this)
        output = TextView(this).apply {
            textSize = 13f
            setTextColor(green)
            typeface = Typeface.MONOSPACE
            text = "MAX Console preview\nКоманды: help, status, apps, defender, settings, clear, exit\n\nmax@device:~$ "
            setPadding(0, 18, 0, 18)
        }
        scroll.addView(output)
        root.addView(scroll, LinearLayout.LayoutParams(-1, 0, 1f))
        command = EditText(this).apply {
            hint = "Введите команду"
            setHintTextColor(Color.GRAY)
            setTextColor(Color.WHITE)
            typeface = Typeface.MONOSPACE
            setSingleLine(true)
            imeOptions = EditorInfo.IME_ACTION_DONE
            setOnEditorActionListener { _, _, _ -> execute(); true }
        }
        root.addView(command)
        root.addView(Button(this).apply { text = "Выполнить"; setOnClickListener { execute() } })
        root.addView(Button(this).apply { text = "Закрыть консоль"; setOnClickListener { finish() } })
        setContentView(root)
    }

    private fun execute() {
        val raw = command.text.toString().trim()
        if (raw.isEmpty()) return
        val cmd = raw.lowercase()
        val result = when (cmd) {
            "help" -> "Доступно: help, status, apps, defender, settings, clear, exit"
            "status" -> "MAX OS Launcher запущен. Защита Defender: предварительный режим. Это не системный root-доступ."
            "apps" -> "Список приложений доступен на главном экране MAX OS."
            "defender" -> { startActivity(Intent(this, DefenderActivity::class.java)); "Открываю MAX Defender…" }
            "settings" -> { startActivity(Intent(android.provider.Settings.ACTION_SETTINGS)); "Открываю настройки Android…" }
            "clear" -> { output.text = "MAX Console\nmax@device:~$ "; command.setText(""); return }
            "exit" -> { finish(); return }
            else -> "Неизвестная команда. Введите help."
        }
        output.append("$raw\n$result\n\nmax@device:~$ ")
        command.setText("")
    }
}
