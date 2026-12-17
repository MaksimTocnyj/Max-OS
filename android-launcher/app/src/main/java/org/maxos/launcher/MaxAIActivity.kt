package org.maxos.launcher

import android.app.Activity
import android.graphics.Color
import android.graphics.Typeface
import android.os.Bundle
import android.view.Gravity
import android.view.ViewGroup
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.util.concurrent.Executors

class MaxAIActivity : Activity() {
    private val worker = Executors.newSingleThreadExecutor()
    private lateinit var transcript: TextView
    private lateinit var endpoint: EditText
    private lateinit var token: EditText
    private lateinit var prompt: EditText
    private val prefs by lazy { getSharedPreferences("max_ai_config", MODE_PRIVATE) }
    private val green = Color.rgb(115, 239, 167)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(9, 17, 30)
        window.navigationBarColor = Color.rgb(9, 17, 30)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(18), dp(20), dp(18), dp(16))
            setBackgroundColor(Color.rgb(9, 17, 30))
        }
        root.addView(label("✦  MAX AI", 27f, Color.WHITE))
        root.addView(label("Интеллект GENE • подключение к собственному API", 13f, green))
        endpoint = EditText(this).apply {
            setSingleLine(true); hint = "HTTPS URL, например https://your-host/v1/chat"
            setTextColor(Color.WHITE); setHintTextColor(Color.GRAY)
            setText(prefs.getString("url", "") ?: "")
        }
        root.addView(endpoint, match())
        token = EditText(this).apply {
            setSingleLine(true); hint = "API token (хранится локально на устройстве)"
            inputType = 0x81
            setTextColor(Color.WHITE); setHintTextColor(Color.GRAY)
            setText(prefs.getString("token", "") ?: "")
        }
        root.addView(token, match())
        root.addView(Button(this).apply {
            text = "Сохранить подключение"
            setOnClickListener {
                val url = endpoint.text.toString().trim()
                if (!url.startsWith("https://")) { append("Для удалённого API требуется HTTPS."); return@setOnClickListener }
                prefs.edit().putString("url", url).putString("token", token.text.toString()).apply()
                append("Настройки подключения сохранены локально.")
            }
        }, match())
        val scroll = ScrollView(this)
        transcript = label("MAX AI готов. Укажи HTTPS endpoint и токен своего сервера.\n", 14f, green)
        transcript.typeface = Typeface.MONOSPACE
        scroll.addView(transcript)
        root.addView(scroll, LinearLayout.LayoutParams(-1, 0, 1f))
        prompt = EditText(this).apply {
            hint = "Спроси MAX AI о GENE…"; setTextColor(Color.WHITE); setHintTextColor(Color.GRAY)
        }
        root.addView(prompt, match())
        root.addView(Button(this).apply {
            text = "Отправить"
            setOnClickListener { sendMessage() }
        }, match())
        root.addView(Button(this).apply { text = "Назад"; setOnClickListener { finish() } }, match())
        setContentView(root)
    }

    private fun sendMessage() {
        val message = prompt.text.toString().trim()
        val url = endpoint.text.toString().trim()
        val secret = token.text.toString()
        if (message.isEmpty()) return
        if (!url.startsWith("https://") || secret.length < 24) {
            append("Сначала укажи HTTPS endpoint и токен длиной не менее 24 символов.")
            return
        }
        prompt.setText("")
        append("Ты: $message\nMAX AI: запрос отправлен…\n")
        worker.execute {
            val answer = try {
                val conn = (URL(url).openConnection() as HttpURLConnection).apply {
                    requestMethod = "POST"; connectTimeout = 10000; readTimeout = 95000
                    doOutput = true
                    setRequestProperty("Content-Type", "application/json")
                    setRequestProperty("Authorization", "Bearer $secret")
                }
                try {
                    conn.outputStream.use { it.write(JSONObject().put("message", message).toString().toByteArray(Charsets.UTF_8)) }
                    val stream = if (conn.responseCode in 200..299) conn.inputStream else conn.errorStream
                    val body = stream.bufferedReader().use { it.readText() }
                    if (conn.responseCode !in 200..299) "Ошибка API: HTTP ${conn.responseCode}"
                    else JSONObject(body).optString("answer", "Пустой ответ API")
                } finally { conn.disconnect() }
            } catch (_: Exception) { "Не удалось подключиться. Проверь URL, токен и доступность MAX AI." }
            runOnUiThread { if (!isFinishing) append("MAX AI: $answer\n") }
        }
    }

    private fun append(s: String) { transcript.append(s) }
    private fun label(s: String, size: Float, color: Int) = TextView(this).apply {
        text = s; textSize = size; setTextColor(color); setPadding(0, dp(8), 0, dp(8))
    }
    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()
    private fun match() = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
    override fun onDestroy() { worker.shutdownNow(); super.onDestroy() }
}
