package org.maxos.launcher

import android.app.Activity
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.widget.*
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class MaxNotesActivity : Activity() {
    private val prefs by lazy { getSharedPreferences("max_notes", MODE_PRIVATE) }
    private lateinit var list: LinearLayout
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(246,247,251); window.navigationBarColor = Color.rgb(246,247,251)
        window.decorView.systemUiVisibility = 0x2000 or 0x10
        val root = LinearLayout(this).apply { orientation = 1; setPadding(22,24,22,18); setBackgroundColor(Color.rgb(246,247,251)) }
        root.addView(TextView(this).apply { text="Заметки"; textSize=30f; setTextColor(Color.rgb(28,32,48)) })
        root.addView(TextView(this).apply { text="Твои мысли остаются на устройстве"; textSize=13f; setTextColor(Color.GRAY); setPadding(0,4,0,18) })
        val input = EditText(this).apply { hint="Новая заметка…"; minLines=3; gravity=48; setPadding(14,12,14,12); background=card() }
        root.addView(input, LinearLayout.LayoutParams(-1,-2))
        root.addView(Button(this).apply { text="Сохранить заметку"; setOnClickListener {
            val value=input.text.toString().trim()
            if(value.isNotEmpty()) { val all=prefs.getString("items","") ?: ""; prefs.edit().putString("items", (value+"\n"+all).trim()).apply(); input.setText(""); render() }
        } })
        list=LinearLayout(this).apply { orientation=1 }
        val scroll=ScrollView(this); scroll.addView(list); root.addView(scroll, LinearLayout.LayoutParams(-1,0,1f))
        root.addView(Button(this).apply { text="Назад"; setOnClickListener { finish() } })
        setContentView(root); render()
    }
    private fun render() {
        list.removeAllViews()
        val entries=(prefs.getString("items","") ?: "").lines().filter { it.isNotBlank() }
        if(entries.isEmpty()) list.addView(TextView(this).apply { text="Пока пусто. Создай первую заметку."; setTextColor(Color.GRAY); setPadding(4,24,4,24) })
        entries.forEachIndexed { index, text ->
            val row=LinearLayout(this).apply { orientation=1; setPadding(15,13,15,13); background=card() }
            row.addView(TextView(this).apply { this.text=text; textSize=15f; setTextColor(Color.rgb(35,39,55)) })
            row.addView(TextView(this).apply { this.text="Удалить"; textSize=12f; setTextColor(Color.rgb(190,75,95)); setPadding(0,10,0,0); setOnClickListener {
                val next=entries.toMutableList(); next.removeAt(index); prefs.edit().putString("items",next.joinToString("\n")).apply(); render()
            } })
            list.addView(row, LinearLayout.LayoutParams(-1,-2).apply { topMargin=10 })
        }
    }
    private fun card()=GradientDrawable().apply { setColor(Color.WHITE); cornerRadius=22f }
}