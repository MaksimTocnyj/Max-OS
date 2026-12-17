package org.maxos.launcher

import android.app.Activity
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.Gravity
import android.widget.*

class MaxGramActivity : Activity() {
    private val prefs by lazy { getSharedPreferences("maxgram_local", MODE_PRIVATE) }
    private lateinit var messages: LinearLayout
    private lateinit var input: EditText
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor=Color.rgb(246,247,251); window.navigationBarColor=Color.rgb(246,247,251)
        window.decorView.systemUiVisibility=0x2000 or 0x10
        val root=LinearLayout(this).apply { orientation=1; setPadding(18,20,18,14); setBackgroundColor(Color.rgb(246,247,251)) }
        root.addView(TextView(this).apply { text="MaxGram"; textSize=29f; setTextColor(Color.rgb(28,32,48)) })
        root.addView(TextView(this).apply { text="Локальный режим • сообщения хранятся на устройстве"; textSize=11f; setTextColor(Color.GRAY); setPadding(0,4,0,12) })
        val scroll=ScrollView(this); messages=LinearLayout(this).apply { orientation=1; setPadding(0,8,0,8) }; scroll.addView(messages)
        root.addView(scroll,LinearLayout.LayoutParams(-1,0,1f))
        input=EditText(this).apply { hint="Написать сообщение…"; setSingleLine(true); setPadding(14,4,14,4); background=GradientDrawable().apply { setColor(Color.WHITE); cornerRadius=24f } }
        val send=Button(this).apply { text="Отправить"; setOnClickListener { send() } }
        root.addView(input); root.addView(send)
        root.addView(Button(this).apply { text="Очистить локальный чат"; setOnClickListener { prefs.edit().remove("history").apply(); render() } })
        root.addView(Button(this).apply { text="Назад"; setOnClickListener { finish() } })
        setContentView(root); render()
    }
    private fun send() {
        val text=input.text.toString().trim(); if(text.isEmpty()) return
        val history=prefs.getString("history","") ?: ""
        prefs.edit().putString("history",(history+"Ты: "+text+"\n").takeLast(12000)).apply()
        input.setText(""); render()
    }
    private fun render() {
        messages.removeAllViews()
        val history=prefs.getString("history","") ?: ""
        if(history.isBlank()) messages.addView(TextView(this).apply { text="Здесь появятся твои сообщения. Сетевой обмен и аккаунты MAX ID ещё не подключены."; setTextColor(Color.GRAY); setPadding(10,20,10,20) })
        history.lines().filter { it.isNotBlank() }.forEach { line ->
            val bubble=TextView(this).apply {
                text=line; textSize=14f; setTextColor(Color.rgb(35,39,55)); setPadding(14,11,14,11)
                background=GradientDrawable().apply { setColor(Color.WHITE); cornerRadius=20f }
            }
            messages.addView(bubble,LinearLayout.LayoutParams(-1,-2).apply { bottomMargin=8 })
        }
    }
}