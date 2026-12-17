package org.maxos.launcher

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.os.Bundle
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import java.security.KeyFactory
import java.security.Signature
import java.security.spec.X509EncodedKeySpec
import java.util.zip.ZipInputStream
import java.io.ByteArrayOutputStream

/** Local package inspection only. No package execution. */
class DefenderActivity : Activity() {
    private lateinit var status: TextView
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(32, 48, 32, 32)
            setBackgroundColor(Color.rgb(17, 24, 42))
        }
        fun label(s: String, size: Float) = TextView(this).apply {
            text = s
            textSize = size
            setTextColor(Color.WHITE)
            setPadding(0, 12, 0, 12)
        }
        root.addView(label("MAX Defender", 30f))
        root.addView(label("Проверка пакетов MAX • Preview", 16f))
        status = label("Пакет не выбран. Запуск пакетов отключён.", 16f)
        root.addView(status)
        root.addView(Button(this).apply {
            text = "Выбрать пакет для проверки"
            setOnClickListener {
                startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
                    addCategory(Intent.CATEGORY_OPENABLE)
                    type = "*/*"
                }, 10)
            }
        })
        root.addView(Button(this).apply { text = "Назад"; setOnClickListener { finish() } })
        setContentView(root)
    }
    @Deprecated("Legacy activity result")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode != 10 || resultCode != RESULT_OK) return
        val uri = data?.data ?: return
        // Read a bounded archive off the UI thread.
        status.text = "Проверка…"
        Thread {
            val result = try {
                val bytes = contentResolver.openInputStream(uri)?.use { readBounded(it, 16 * 1024 * 1024) }
                    ?: error("Нет доступа")
                inspect(bytes)
            } catch (_: Exception) { "Заблокировано: повреждённый или слишком большой пакет." }
            runOnUiThread { if (!isFinishing && !isDestroyed) status.text = result }
        }.start()
    }
    private fun readBounded(input: java.io.InputStream, limit: Int): ByteArray {
        val out = ByteArrayOutputStream()
        val buf = ByteArray(8192)
        while (true) {
            val n = input.read(buf)
            if (n < 0) break
            require(out.size() + n <= limit)
            out.write(buf, 0, n)
        }
        return out.toByteArray()
    }
    private fun inspect(bytes: ByteArray): String {
        var count = 0
        var total = 0
        var manifest = false
        val names = HashSet<String>()
        ZipInputStream(bytes.inputStream()).use { zip ->
            while (true) {
                val e = zip.nextEntry ?: break
                val name = e.name
                require(++count <= 512 && names.add(name))
                require(!name.startsWith("/") && !name.contains('\\') && !name.split('/').contains(".."))
                val content = readBounded(zip, 32 * 1024 * 1024 - total)
                total += content.size
                if (name == "manifest.json") manifest = true
                zip.closeEntry()
            }
        }
        if (!manifest) return "Заблокировано: нет manifest.json."
        return "Структура ZIP проверена. Заблокировано: доверенная подпись ещё не настроена. Запуск отключён."
    }
}
