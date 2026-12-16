import re,os
p='android/app/src/main/AndroidManifest.xml'
m=open(p).read()
perms=['ACCESS_FINE_LOCATION','ACCESS_COARSE_LOCATION','POST_NOTIFICATIONS','SCHEDULE_EXACT_ALARM','USE_EXACT_ALARM','VIBRATE','RECEIVE_BOOT_COMPLETED','INTERNET']
add=''.join(f'    <uses-permission android:name="android.permission.{x}"/>\n' for x in perms if x not in m)
m=m.replace('</manifest>',add+'</manifest>')
open(p,'w').write(m)
d='android/app/src/main/java/uz/nur/app';os.makedirs(d,exist_ok=True)
open(d+'/MainActivity.java','w').write('''package uz.nur.app;
import android.os.Bundle;
import android.view.Display;
import android.view.Window;
import android.view.WindowManager;
import com.getcapacitor.BridgeActivity;
public class MainActivity extends BridgeActivity {
  @Override public void onCreate(Bundle b){
    super.onCreate(b);
    try{
      Window w=getWindow(); WindowManager.LayoutParams p=w.getAttributes();
      Display.Mode best=null;
      for(Display.Mode m: getWindowManager().getDefaultDisplay().getSupportedModes()){
        if(best==null||m.getRefreshRate()>best.getRefreshRate()) best=m;
      }
      if(best!=null){ p.preferredDisplayModeId=best.getModeId(); w.setAttributes(p); }
    }catch(Exception e){}
  }
}
''')

import shutil
os.makedirs('android/app/src/main/res/raw',exist_ok=True)
shutil.copy('azon/azan.m4a','android/app/src/main/res/raw/azan.m4a')
