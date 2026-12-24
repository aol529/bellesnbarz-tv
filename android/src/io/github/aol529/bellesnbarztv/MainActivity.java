package io.github.aol529.bellesnbarztv;
import android.app.Activity;
import android.os.Bundle;
import android.content.Intent;
import android.net.Uri;
import android.webkit.*;
import android.view.WindowInsets;
import java.io.*;
import android.util.Base64;

public class MainActivity extends Activity {
 private static final String HOME="https://appassets.androidplatform.net/index.html";
 private WebView web;
 private PermissionRequest pending;
 private ValueCallback<Uri[]> picker;
 private OutputStream sink;
 private boolean selecting;
 public void onCreate(Bundle state){
  super.onCreate(state);
  web=new WebView(this);
  setContentView(web);
  if(android.os.Build.VERSION.SDK_INT>=35){
   web.setOnApplyWindowInsetsListener((v,i)->{
    android.graphics.Insets pad=i.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
    v.setPadding(pad.left,pad.top,pad.right,pad.bottom);return i;
   });
  }
  web.setBackgroundColor(0xff101315);
  WebSettings settings=web.getSettings();
  settings.setJavaScriptEnabled(true);
  settings.setDomStorageEnabled(true);
  settings.setAllowFileAccess(false);
  settings.setAllowContentAccess(false);
  settings.setMediaPlaybackRequiresUserGesture(false);
  web.setWebViewClient(new WebViewClient(){
   public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest r){
    // The page never navigates; links to the website (the guide) open in the phone's browser.
    String u=r.getUrl().toString();
    if(u.startsWith("https://aol529.github.io/bellesnbarz-tv/"))try{startActivity(new Intent(Intent.ACTION_VIEW,r.getUrl()));}catch(Exception ignored){}
    return true;
   }
   public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest r){
    if(HOME.equals(r.getUrl().toString()))try{
     return new WebResourceResponse("text/html","UTF-8",getAssets().open("index.html"));
    }catch(IOException ignored){}
    return new WebResourceResponse("text/plain","UTF-8",new ByteArrayInputStream(new byte[0]));
   }
  });
  web.setWebChromeClient(new WebChromeClient(){
   public void onPermissionRequest(PermissionRequest r){
    String[] resources=r.getResources();
    if(pending!=null||!r.getOrigin().toString().matches("https://appassets[.]androidplatform[.]net/?")||resources.length!=1){r.deny();return;}
    String p;
    if(PermissionRequest.RESOURCE_VIDEO_CAPTURE.equals(resources[0]))p=android.Manifest.permission.CAMERA;
    else if(PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(resources[0]))p=android.Manifest.permission.RECORD_AUDIO;
    else {r.deny();return;}
    if(checkSelfPermission(p)==0)r.grant(resources);
    else {pending=r;requestPermissions(new String[]{p},3);}
   }
   public void onPermissionRequestCanceled(PermissionRequest r){if(pending==r)pending=null;}
   public boolean onShowFileChooser(WebView v,ValueCallback<Uri[]> cb,FileChooserParams params){
    if(picker!=null)picker.onReceiveValue(null);
    picker=cb;
    try{startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("application/json"),1);}
    catch(Exception e){picker=null;cb.onReceiveValue(null);}
    return true;
   }
  });
  web.addJavascriptInterface(new Files(),"BnbFiles");
  web.loadUrl(HOME);
 }
 public void onRequestPermissionsResult(int id,String[] names,int[] results){
  super.onRequestPermissionsResult(id,names,results);
  if(id==3&&pending!=null){
   PermissionRequest r=pending;pending=null;
   if(results.length==1&&results[0]==0)r.grant(r.getResources());else r.deny();
  }
 }
 private android.speech.tts.TextToSpeech speech;
 private boolean speechReady, foreground;
 private Runnable waiting;
 private void voiceError(){
  waiting=null;
  web.evaluateJavascript("document.getElementById('coachStatus').textContent='No offline English voice ready. Check Android text-to-speech settings.'",null);
 }
 private void speakLocal(String words,float speed,float volume){
  if(!foreground)return;
  Runnable play=()->{
   android.os.Bundle config=new android.os.Bundle();
   config.putFloat(android.speech.tts.TextToSpeech.Engine.KEY_PARAM_VOLUME,volume);
   speech.setSpeechRate(speed);
   if(speech.speak(words,android.speech.tts.TextToSpeech.QUEUE_FLUSH,config,"coach")<0)voiceError();
  };
  if(speechReady){play.run();return;}
  waiting=play;
  if(speech!=null)return;
  speech=new android.speech.tts.TextToSpeech(this,status->runOnUiThread(()->{
   if(speech==null)return;
   if(status==android.speech.tts.TextToSpeech.SUCCESS&&speech.getVoices()!=null){
    for(android.speech.tts.Voice voice:speech.getVoices()){
     if("en".equals(voice.getLocale().getLanguage())&&!voice.isNetworkConnectionRequired()
       &&!voice.getFeatures().contains(android.speech.tts.TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED)
       &&speech.setVoice(voice)==android.speech.tts.TextToSpeech.SUCCESS){
      speechReady=true;
      if(foreground&&waiting!=null)waiting.run();
      waiting=null;return;
     }
    }
   }
   speech.shutdown();speech=null;voiceError();
  }));
 }
 protected void onResume(){super.onResume();foreground=true;}
 protected void onPause(){foreground=false;waiting=null;if(speech!=null)speech.stop();super.onPause();}

 public class Files {
  @JavascriptInterface public void coachSpeak(String text,double rate,double volume){
   if(text!=null&&text.length()<=200)runOnUiThread(()->speakLocal(text,(float)rate,(float)volume));
  }
  /** The website's address through the phone's share sheet. */
  @JavascriptInterface public void shareSite(){
   runOnUiThread(()->{try{startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain")
     .putExtra(Intent.EXTRA_TEXT,"Belle\u2019s n\u2019 Barz TV: workout timer and big screen. https://aol529.github.io/bellesnbarz-tv/"),"Share"));}catch(Exception ignored){}});
  }
  @JavascriptInterface public void coachStop(){
   runOnUiThread(()->{waiting=null;if(speech!=null)speech.stop();});
  }
  /** Screen stays on while a workout runs (the page asks; Wake Lock isn't in WebView). */
  @JavascriptInterface public void awake(boolean on){
   runOnUiThread(()->{if(on)getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);else getWindow().clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);});
  }
  @JavascriptInterface public void choose(String name){
   runOnUiThread(()->{
    if(selecting||!name.matches("BnB-[A-Za-z0-9-]+[.](json|mp4|webm)"))return;
    selecting=true;
    String type=name.endsWith("json")?"application/json":name.endsWith("mp4")?"video/mp4":"video/webm";
    try{startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType(type).putExtra(Intent.EXTRA_TITLE,name),2);}
    catch(Exception e){selecting=false;web.evaluateJavascript("receiveDestination(false)",null);}
   });
  }
  @JavascriptInterface public boolean write(String chunk){
   if(chunk.length()>90000||sink==null)return false;
   try{sink.write(Base64.decode(chunk,Base64.DEFAULT));return true;}catch(Exception e){return false;}
  }
  @JavascriptInterface public boolean finish(){
   try{if(sink==null)return false;sink.close();return true;}catch(IOException e){return false;}finally{sink=null;}
  }
 }
 protected void onActivityResult(int request,int result,Intent data){
  super.onActivityResult(request,result,data);
  Uri uri=result==RESULT_OK&&data!=null?data.getData():null;
  if(request==1&&picker!=null){picker.onReceiveValue(uri==null?null:new Uri[]{uri});picker=null;}
  if(request==2){
   selecting=false;
   if(uri!=null)try{sink=getContentResolver().openOutputStream(uri,"wt");}catch(Exception ignored){}
   web.evaluateJavascript("receiveDestination("+(sink!=null)+")",null);
  }
 }
 public void onBackPressed(){web.evaluateJavascript("backToTrain()",value->{if(!"true".equals(value))moveTaskToBack(true);});}
 protected void onDestroy(){if(speech!=null){speech.shutdown();speech=null;}new Files().finish();web.destroy();super.onDestroy();}
}
