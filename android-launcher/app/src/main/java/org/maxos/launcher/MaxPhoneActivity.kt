package org.maxos.launcher

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.net.Uri
import android.os.Bundle
import android.view.Gravity
import android.widget.Button
import android.widget.GridLayout
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast

class MaxPhoneActivity : Activity() {
    private lateinit var number: TextView
    private val secret = "*0#00*0"
    private val bg = Color.rgb(249, 235, 226)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = bg
        window.navigationBarColor = bg
        window.decorView.systemUiVisibility = android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR or android.view.View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            setPadding(18, 26, 18, 18)
            setBackgroundColor(bg)
        }
        val title = TextView(this).apply {
            text = "MAX Phone"
            textSize = 25f
            setTextColor(Color.rgb(65, 53, 44))
            gravity = Gravity.CENTER
        }
        root.addView(title)
        number = TextView(this).apply {
            text = ""
            textSize = 32f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(38, 32, 28))
            typeface = Typeface.create("sans-serif-light", Typeface.NORMAL)
            setPadding(0, 30, 0, 24)
            minHeight = 90
        }
        root.addView(number)
        val grid = GridLayout(this).apply { columnCount = 3 }
        val keys = listOf("1","2","3","4","5","6","7","8","9","*","0","#")
        keys.forEach { key ->
            val b = Button(this).apply {
                text = key
                textSize = 25f
                setTextColor(Color.rgb(45, 39, 34))
                background = GradientDrawable().apply {
                    cornerRadius = 60f
                    setColor(Color.rgb(255, 250, 246))
                }
                setOnClickListener {
                    number.text = number.text.toString() + key
                    if (number.text.toString() == secret) {
                        number.text = ""
                        startActivity(Intent(this@MaxPhoneActivity, MaxTerminalActivity::class.java))
                    }
                }
            }
            grid.addView(b, GridLayout.LayoutParams().apply {
                width = 0
                height = dp(76)
                columnSpec = GridLayout.spec(GridLayout.UNDEFINED, 1f)
                setMargins(dp(5), dp(5), dp(5), dp(5))
            })
        }
        root.addView(grid, LinearLayout.LayoutParams(-1, 0, 1f))
        val actions = LinearLayout(this).apply { gravity = Gravity.CENTER }
        actions.addView(Button(this).apply {
            text = "⌫"
            setOnClickListener { number.text = number.text.toString().dropLast(1) }
        })
        actions.addView(Button(this).apply {
            text = "Позвонить"
            setOnClickListener {
                val n = number.text.toString()
                if (n.isBlank()) return@setOnClickListener
                try { startActivity(Intent(Intent.ACTION_DIAL, Uri.fromParts("tel", n, null))) }
                catch (_: Exception) { Toast.makeText(this@MaxPhoneActivity, "Не удалось открыть приложение телефона", Toast.LENGTH_SHORT).show() }
            }
        })
        actions.addView(Button(this).apply {
            text = "Назад"
            setOnClickListener { finish() }
        })
        root.addView(actions)
        setContentView(root)
    }
    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()
}
