import re
B='V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/'
def edit(f, pairs):
    s=open(B+f,encoding='utf-8').read()
    for a,b in pairs:
        s,n=re.subn(a,lambda m:b,s,count=1)
        assert n==1,(f,a)
    open(B+f,'w',encoding='utf-8').write(s)

T='compose/Theme.kt'
s=open(B+T,encoding='utf-8').read()
i=s.index('private val DarkColor'); j=s.index('// Semantic Colors')
block=s[i:j]
colors=dict(primary='B5DB4A',onPrimary='16220C',primaryContainer='2B3D1C',onPrimaryContainer='D9F27A',
 secondary='B5DB4A',onSecondary='16220C',secondaryContainer='2B3D1C',onSecondaryContainer='D9F27A',
 background='0E1A12',onBackground='E8F5EE',surface='0E1A12',onSurface='E8F5EE',onSurfaceVariant='7FA392',
 outlineVariant='273A24',surfaceContainerLowest='0A130D',surfaceContainerLow='111E15',
 surfaceContainer='132117',surfaceContainerHigh='17281C',surfaceContainerHighest='1D3023')
for k,v in colors.items():
    block=re.sub(r'(\b%s = Color\(0xFF)\w{6}'%k, lambda m:m.group(1)+v, block)
open(B+T,'w',encoding='utf-8').write(s[:i]+block+s[j:])
edit(T,[(r'darkTheme: Boolean = resolveDarkTheme\(\)','darkTheme: Boolean = true'),
 (r'dynamicColor && Build','false && Build'),
 (r'colorConfigType = Color\(0xFF\w{6}\)','colorConfigType = Color(0xFFB5DB4A)'),
 (r'colorFabActive = Color\(0xFF\w{6}\)','colorFabActive = Color(0xFFB5DB4A)')])

M='main/component/MainScreen.kt'
edit(M,[
 (r'var showDelAllConfirm by','var tab by rememberSaveable { mutableIntStateOf(0) }\n    var showDelAllConfirm by'),
 (r'topBar = \{\s*MainTopBar\(','topBar = {\n                if (tab != 1) AvatarTitle { onAction(MainAction.UpdateSubscriptions) } else MainTopBar('),
 (r'floatingActionButton = \{\},','bottomBar = { AvatarNav(tab) { tab = it } },'),
 (r'if \(groups\.isNotEmpty\(\)\) \{\s*Column\(','if (tab != 2 && groups.isNotEmpty()) {\n                    Column('),
 (r'end = innerPadding\.calculateEndPadding\(layoutDirection\)\n','end = innerPadding.calculateEndPadding(layoutDirection),\n                                bottom = innerPadding.calculateBottomPadding()\n'),
 (r'if \(groups\.size > 1\) \{','if (tab == 0) AvatarPower(isRunning, displayText, onAction)\n                        if (groups.size > 1) {'),
 (r'(?s)MainBottomBar\(.*?it\.height \}\s*\)','if (tab == 2) AvatarSettings(onNavigate, Modifier.padding(innerPadding))'),
])

open(B+'main/component/AvatarUi.kt','w',encoding='utf-8').write('''package com.v2ray.ang.ui.mobile.main.component

import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.*
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.v2ray.ang.ui.mobile.main.MainAction

@Composable
fun AvatarTitle(onRefresh: () -> Unit) {
    Row(Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 20.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically) {
        Text("Avatar VPN", Modifier.weight(1f), color = MaterialTheme.colorScheme.primary,
            style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.Bold)
        TextButton(onClick = onRefresh) { Text("Обновить") }
    }
}

@Composable
fun AvatarPower(isRunning: Boolean, status: String, onAction: (MainAction) -> Unit) {
    val c = MaterialTheme.colorScheme
    val mark = if (isRunning) c.primary else c.onSurfaceVariant
    Column(Modifier.fillMaxWidth().padding(12.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        Box(Modifier.size(170.dp).clip(CircleShape).background(c.surfaceContainerHigh)
            .border(3.dp, if (isRunning) c.primary else c.outlineVariant, CircleShape)
            .clickable { onAction(MainAction.ToggleService) }, contentAlignment = Alignment.Center) {
            Canvas(Modifier.size(64.dp)) {
                val w = 7.dp.toPx()
                drawArc(mark, -55f, 290f, false, style = Stroke(w, cap = StrokeCap.Round))
                drawLine(mark, Offset(size.width / 2, -w), Offset(size.width / 2, size.height / 2), w, StrokeCap.Round)
            }
        }
        Text(status, Modifier.padding(top = 12.dp).clickable { onAction(MainAction.TestCurrentServer) },
            color = c.onSurfaceVariant)
    }
}

@Composable
fun AvatarNav(tab: Int, onSelect: (Int) -> Unit) {
    NavigationBar {
        listOf("Главная" to "⌂", "Серверы" to "☰", "Настройки" to "⚙").forEachIndexed { i, item ->
            NavigationBarItem(selected = tab == i, onClick = { onSelect(i) },
                icon = { Text(item.second, style = MaterialTheme.typography.titleLarge) },
                label = { Text(item.first) })
        }
    }
}

@Composable
fun AvatarSettings(onNavigate: (MainDestination) -> Unit, modifier: Modifier = Modifier) {
    Column(modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp)) {
        MainDestination.entries.forEach { d ->
            Card(onClick = { onNavigate(d) }, modifier = Modifier.fillMaxWidth()) {
                Row(Modifier.padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
                    Icon(painterResource(d.iconRes), null, tint = MaterialTheme.colorScheme.primary)
                    Text(stringResource(d.labelRes), Modifier.padding(start = 16.dp))
                }
            }
        }
    }
}
''')
print('OK')
