package com.example.aicommsfirewall.services

import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification
import android.util.Log

class NotificationCaptureService : NotificationListenerService() {

    override fun onNotificationPosted(sbn: StatusBarNotification) {
        val packageName = sbn.packageName
        val extras = sbn.notification.extras
        val title = extras.getString("android.title")
        val text = extras.getCharSequence("android.text")?.toString()

        if (text != null) {
            Log.d("NotificationCapture", "Received from $packageName: $title - $text")
            // TODO: Send to AI Backend via Repository
        }
    }

    override fun onNotificationRemoved(sbn: StatusBarNotification) {
        // Handle notification dismissal
    }
}
