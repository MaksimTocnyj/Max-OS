package org.maxos.launcher

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.widget.*

class MaxMarketActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor=Color.rgb(246,247,251); window.navigationBarColor=Color.rgb(246,247,251)
        window.decorView.systemUiVisibility=0x2000 or 0x10
        val root=LinearLayout(this).apply { orientation=1; setPadding(22,24,22,18); setBackgroundColor(Color.rgb(246,247,251)) }
        root.addView(TextView(this).apply { text="MAX Market"; textSize=30f; setTextColor(Color.rgb(28,32,48)) })
        root.addView(TextView(this).apply { text="Каталог инструментов MAX OS"; textSize=13f; setTextColor(Color.GRAY); setPadding(0,4,0,18) })
        val scroll=ScrollView(this); val list=LinearLayout(this).apply { orientation=1 }; scroll.addView(list)
        val items=listOf(
            Triple("MAX AI","Ассистент и интерфейс подключения к твоему API",MaxAIActivity::class.java),
            Triple("MaxGram","Локальный прототип сообщений",MaxGramActivity::class.java),
            Triple("Заметки","Личные заметки с хранением на устройстве",MaxNotesActivity::class.java),
            Triple("MAX Defender","Проверка структуры ZIP-пакетов",DefenderActivity::class.java),
            Triple("MAX Terminal","Командная консоль-песочница",MaxTerminalActivity::class.java),
            Triple("MAX Phone","Набор номера через системное приложение",MaxPhoneActivity::class.java)
        )
        items.forEach { item ->
            val card=LinearLayout(this).apply { orientation=1; setPadding(16,15,16,15); background=GradientDrawable().apply { setColor(Color.WHITE); cornerRadius=22f } }
            card.addView(TextView(this).apply { text=item.first; textSize=17f; setTextColor(Color.rgb(30,34,52)) })
            card.addView(TextView(this).apply { text=item.second; textSize=12f; setTextColor(Color.GRAY); setPadding(0,5,0,8) })
            card.addView(Button(this).apply { text="Открыть"; setOnClickListener { startActivity(Intent(this@MaxMarketActivity,item.third)) } })
            list.addView(card,LinearLayout.LayoutParams(-1,-2).apply { bottomMargin=12 })
        }
        root.addView(scroll,LinearLayout.LayoutParams(-1,0,1f))
        root.addView(TextView(this).apply { text="Пока это встроенный каталог. Установка сторонних .max-приложений появится после создания безопасного runtime."; textSize=11f; setTextColor(Color.GRAY); setPadding(2,12,2,12) })
        root.addView(Button(this).apply { text="Назад"; setOnClickListener { finish() } })
        setContentView(root)
    }
}